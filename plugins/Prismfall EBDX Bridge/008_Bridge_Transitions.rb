#===============================================================================
# Prismfall EBDX Bridge - staged in-room transitions (STAGED_TRANSITIONS, 001)
#-------------------------------------------------------------------------------
# EBDX's live swap (BattleSceneRoom#reconfigure with a Color) fades a flat,
# screen-sized colour card over the whole room for 8 frames, rebuilds the room
# under it and fades the card out: for a moment the battlers float on nothing,
# then everything of the new room (glints, plumes, glow layers) pops in at once.
# A staged transition plays the change inside the room instead, as room layers
# (so EBDX's camera moves it with the room and the battlers stay on top):
#
#   0.00 s  impact      a glow and a perspective ring at the base opposite the
#                       last move's user (the foe's base if no move), and the
#                       motif's burst (spray, flames, steam)
#   0.2 s   front       the new room is revealed band by band (STAGED_ART bands,
#                       cut from an arrival-time map per motif). Each band: the
#                       ground just ahead reacts (preheat: heat shimmer, or a
#                       shade: wet sand, scorched grass), then the band appears
#                       under its front (hkNN: white-hot glass edge, foam crest,
#                       flame line...) which cools or fades; particles spawn
#                       where the front passes (steam, spray, flames, smoke).
#                       "Hold" fronts (ash quench) are the OLD room's own lava,
#                       kept over the reveal until their band, then cooled dark.
#                       The old room's own animated layers and particles fade
#                       out as it is covered.
#   ~1.5 s  swap        the room is rebuilt under the finished reveal (identical
#                       pixels, so nothing pops); the new room's layers and
#                       particles fade in while the reveal layer fades away
#   after   detail      ltNN flashes through each band after its front (glass
#                       crackle, glints on the water, embers, flaring seams)
#   ~2.2 s  done        (the field's own message follows, as before)
#
# Times are at 60 fps and scale with Graphics.frame_rate. Any error falls back to
# an instant rebuild (logged), so a bad asset can never stall a battle.
#===============================================================================
module PrismfallEBDX
  # Default timing (frames at 60 fps); a STAGED_TRANSITIONS entry may override any key with :timing.
  STAGED_TIMING = {
    :band0      => 12,    # first band starts revealing (after the impact reads)
    :step       => 5.0,   # frames between bands
    :band_in    => 6,     # a band's fade-in
    :preheat    => 9,     # the ground ahead of the band reacts
    :cool       => 20,    # the front's colour cools / fades
    :crack_lag  => 16,    # detail layer after the band
    :crack_life => 20,
    :glow       => 34,    # impact glow life
    :ring       => 30,    # impact ring life
    :old_out    => [10, 80],
    :swap_after => 7,     # frames after the last band starts
    :new_in     => [6, 40],   # after the swap
    :acc_out    => [12, 38],  # after the swap: the reveal layer fades, the new room's own layers show
    :puff_life  => 56,
    :max        => 150
  }
  WHITE_HOT = [255, 252, 236]
  COOL_MID  = [255, 140, 50]
  COOL_END  = [180, 60, 20]

  module_function

  def staged?(trans)
    return trans.is_a?(Symbol) && defined?(STAGED_TRANSITIONS) && STAGED_TRANSITIONS.key?(trans)
  end

  def staged_fallback(trans)
    return trans if !staged?(trans)
    return STAGED_TRANSITIONS[trans][:fallback] || [255, 255, 255]
  end

  # :foe = the impact is on the foe's base (the player's side used the move), :player = on the player's.
  def impact_side(battle)
    u = battle.respond_to?(:lastMoveUser) ? battle.lastMoveUser : -1
    return :foe if !u.is_a?(Integer) || u < 0
    return u.even? ? :foe : :player
  rescue StandardError
    return :foe
  end
end

if defined?(BattleSceneRoom) && defined?(EliteBattle)
  class BattleSceneRoom
    # Plays a staged transition into `data`. Returns false (nothing done) when the
    # transition's art doesn't fit the new room; the caller then uses the fallback fade.
    def prismfall_staged(data, name, impact = :foe)
      tr = PrismfallEBDX::STAGED_TRANSITIONS[name]
      set = tr && defined?(PrismfallEBDX::STAGED_ART) ? PrismfallEBDX::STAGED_ART[tr[:art]] : nil
      return false if !set || data["backdrop"].to_s != set[:art].to_s
      imp = set[:impacts][impact] || set[:impacts][:foe]
      impact = set[:impacts][impact] ? impact : :foe
      dir = set[:dir] + impact.to_s + "/"
      return false if !imp || !pbResolveBitmap(dir + "rv00") || !pbResolveBitmap(set[:dir] + "glow")
      return false if (set[:sheets] || {}).any? { |_k, (f, _n)| !pbResolveBitmap(set[:dir] + f) }
      @pftr = { :tr => tr, :set => set, :imp => imp, :dir => dir, :data => data, :swapped => false, :sheets => {} }
      begin
        prismfall_staged_run
      rescue StandardError => e
        PrismfallEBDX.log_error("BattleSceneRoom#prismfall_staged(#{name})", e)
        prismfall_staged_swap if !@pftr[:swapped]
      ensure
        prismfall_staged_cleanup
      end
      return true
    end

    #---------------------------------------------------------------------------
    def prismfall_staged_run
      tr = @pftr[:tr]
      t_ = PrismfallEBDX::STAGED_TIMING.merge(tr[:timing] || {})
      k = Graphics.frame_rate / 60.0
      f = ->(v) { (v * k).round }
      n = @pftr[:set][:bands]
      starts = (0...n).map { |i| f.call(t_[:band0] + i * t_[:step]) }
      swap_at = starts[-1] + f.call(t_[:swap_after])
      inv = 1.0 / PrismfallEBDX.room_scale
      @pftr_zoff = (@sprites["bg"] && @sprites["bg"].z < 0) ? -100 : 0
      @pftr_keys = []
      @pftr_n = 0
      # the reveal layer: finished bands are blitted into one HD-canvas bitmap
      acc = prismfall_tr_canvas("pfimg_trA", Bitmap.new(864, 693), 5, inv)
      bands = Array.new(n)          # { :bmp, :rv, :glow, :lt, :done... }
      parts = []
      imp = @pftr[:imp]
      set_dir = @pftr[:set][:dir]
      (@pftr[:set][:sheets] || {}).each do |kind, (file, cells)|
        @pftr[:sheets][kind] = [Bitmap.new(pbResolveBitmap(set_dir + file)), cells]   # own copies, freed at cleanup
      end
      points = imp[:points] || {}
      rates = tr[:particles] || {}
      front_blend = (tr[:front] == :normal) ? 0 : 1
      pre_mode = tr[:preheat_mode] || :shimmer
      hold = (pre_mode == :hold)
      cool = tr[:cool] || [PrismfallEBDX::COOL_MID, PrismfallEBDX::COOL_END]
      pre = f.call(t_[:preheat])
      bin = f.call(t_[:band_in])
      coolf = f.call(t_[:cool])
      # impact glow and ring (room-space, uniform zoom), and the motif's burst
      glow = prismfall_tr_sprite("pftr_glow", set_dir + "glow", 6, imp[:point], tr[:glow_blend] || 1)
      ring = prismfall_tr_sprite("pftr_ring", set_dir + "ring", 6, imp[:point], tr[:ring_blend] || 1)
      glow_peak = tr[:glow_peak] || 255
      if tr[:burst]
        kind, count = tr[:burst]
        count.times { |j| parts.push(prismfall_tr_particle(kind, imp[:point], inv, rand(3) + j / 4, true)) }
      end
      flakes = []
      old_fx = prismfall_tr_fx_keys
      old_imgs = prismfall_tr_img_levels
      new_fx = nil
      new_imgs = nil
      frame = 0
      last = f.call(t_[:max])
      loop do
        # ---- impact
        g = frame / f.call(t_[:glow]).to_f
        if g <= 1
          glow.param = inv * (0.3 + 1.2 * Math.sqrt(g))
          glow.opacity = g < 0.25 ? glow_peak : glow_peak * (1 - (g - 0.25) / 0.75)
        else
          glow.visible = false
        end
        r = frame / f.call(t_[:ring]).to_f
        if r <= 1
          ring.param = inv * (0.25 + 2.5 * (1 - (1 - r)**2))
          ring.opacity = 230 * (1 - r)
        else
          ring.visible = false
        end
        # ---- bands
        n.times do |i|
          s = frame - starts[i]
          b = bands[i]
          if !b && (hold || s >= -pre - 2)         # held fronts (the old lava) are up from the start
            b = bands[i] = { :done => false }
            hk = Bitmap.new(pbResolveBitmap(@pftr[:dir] + format("hk%02d", i)))
            b[:glow] = prismfall_tr_canvas(format("pfimg_trG%02d", i), hk, 6, inv)
            b[:glow].blend_type = hold ? 0 : front_blend
            b[:glow].opacity = hold ? 255 : 0
          end
          next if !b
          if !b[:rv] && s >= -pre - 2
            b[:bmp] = Bitmap.new(pbResolveBitmap(@pftr[:dir] + format("rv%02d", i)))
            b[:rv] = prismfall_tr_canvas(format("pfimg_trR%02d", i), b[:bmp], 5, inv)
            b[:rv].opacity = 0
          end
          next if !b[:rv]
          if s < 0                                   # preheat: the ground just ahead of the front reacts
            p = (s + pre) / pre.to_f
            if pre_mode == :shimmer && p > 0           # heat shimmer
              b[:glow].color = PrismfallEBDX.to_color(tr[:preheat] || PrismfallEBDX::WHITE_HOT, 255)
              b[:glow].opacity = 70 * p
              b[:glow].ex = (rand(3) - 1) * 0.45
            elsif pre_mode == :shade && p > 0          # a shade runs ahead (wet sand, scorched grass)
              b[:glow].color = PrismfallEBDX.to_color(tr[:preheat] || [0, 0, 0], 255)
              b[:glow].opacity = (tr[:preheat_peak] || 110) * p
            end
          elsif s < bin                              # the band appears under its front
            b[:glow].ex = 0
            b[:rv].opacity = 255 * (s + 1) / bin.to_f
            if hold                                    # the held lava flashes as the quench hits it
              b[:glow].color = PrismfallEBDX.to_color(tr[:flash] || [255, 250, 236], (170 * (1 - s / bin.to_f)).to_i)
            else
              b[:glow].color = Color.new(0, 0, 0, 0)    # the front image's own colours
              b[:glow].opacity = 255 * (s + 1) / bin.to_f
            end
            if s == 0
              rates.each do |kind, rate|
                ((points[kind] || [])[i] || []).each do |pt|
                  c = (rate * (1 + rand(2))).round
                  c = 1 if c == 0 && rand < rate
                  c.times { parts.push(prismfall_tr_particle(kind, pt, inv, frame + rand(4) + (kind == :smoke ? 8 + rand(10) : 0))) }
                end
              end
            end
          elsif s < bin + coolf                      # cooling / fading
            if !b[:done]
              acc.bitmap.blt(0, 0, b[:bmp], b[:bmp].rect)
              prismfall_tr_drop(format("pfimg_trR%02d", i))
              b[:bmp] = nil
              b[:done] = true
            end
            c = (s - bin) / coolf.to_f
            if hold                                    # held lava: red-hot -> dull red -> dark, then gone
              col = prismfall_tr_mix(cool[0], cool[1], c / 0.7)
              b[:glow].color = PrismfallEBDX.to_color(col, (255 * [c / 0.3, 1].min).to_i)
              b[:glow].opacity = c < 0.6 ? 255 : 255 * (1 - c) / 0.4
            elsif cool == :fade
              b[:glow].color = Color.new(0, 0, 0, 0)
              b[:glow].opacity = 255 * (1 - c)**1.4
            else                                       # white-hot -> orange -> dull red -> gone
              col = c < 0.45 ? cool[0] : prismfall_tr_mix(cool[0], cool[1], (c - 0.45) / 0.55)
              b[:glow].color = PrismfallEBDX.to_color(col, (255 * [c / 0.45, 1].min).to_i)
              b[:glow].opacity = 255 * (1 - c)**1.4
            end
          elsif !b[:gone]
            prismfall_tr_drop(format("pfimg_trG%02d", i))
            b[:gone] = true
          end
          # detail through the new room, after the front
          cs = s - f.call(t_[:crack_lag])
          if cs >= 0 && !b[:lt]
            lbmp = Bitmap.new(pbResolveBitmap(@pftr[:dir] + format("lt%02d", i)))
            b[:lt] = prismfall_tr_canvas(format("pfimg_trL%02d", i), lbmp, 7, inv)
            b[:lt].blend_type = 1
          end
          if b[:lt] && !b[:lt_gone]
            life = f.call(t_[:crack_life])
            if cs >= life
              prismfall_tr_drop(format("pfimg_trL%02d", i))
              b[:lt_gone] = true
            else
              q = cs / life.to_f
              b[:lt].opacity = case tr[:detail]
                               when :glint  then (rand < 0.35 ? 255 : 60) * [(1 - q) / 0.5, 1].min
                               when :embers then 255 * (1 - q)**0.8 * (0.55 + rand * 0.45)
                               when :flare  then q < 0.2 ? 255 : 255 * ((1 - q) / 0.8)**1.5
                               else (q < 0.15 ? 255 : 255 * (1 - q)**1.3) * (0.75 + rand * 0.25)
                               end
            end
          end
        end
        # ---- particles
        parts.each { |p| prismfall_tr_update_particle(p, frame, inv, t_) }
        if tr[:ash_fall]                             # ash keeps falling until the swap, then thins out
          want = (tr[:ash_fall] * [frame / f.call(30).to_f, 1].min).to_i
          flakes.push(prismfall_tr_flake(frame)) while frame < swap_at && flakes.length < want
          flakes.each { |p| prismfall_tr_update_flake(p, frame, inv) }
        end
        # ---- the old room's own animated layers and particles fade as it is covered
        o0, o1 = t_[:old_out].map { |v| f.call(v) }
        if !@pftr[:swapped] && frame >= o0
          v = 1 - [(frame - o0) / (o1 - o0).to_f, 1].min
          prismfall_tr_fade(v, old_fx, old_imgs)
        end
        # ---- swap under the finished reveal
        if frame == swap_at && !@pftr[:swapped]
          bands.each_with_index do |b, i|
            next if !b || b[:done] || !b[:bmp]
            acc.bitmap.blt(0, 0, b[:bmp], b[:bmp].rect)
            prismfall_tr_drop(format("pfimg_trR%02d", i))
            b[:bmp] = nil
            b[:done] = true
          end
          prismfall_staged_swap
          new_fx = prismfall_tr_fx_keys
          new_imgs = prismfall_tr_img_levels
          prismfall_tr_fade(0, new_fx, new_imgs)
        end
        if @pftr[:swapped]
          a = frame - swap_at
          n0, n1 = t_[:new_in].map { |v| f.call(v) }
          prismfall_tr_fade([[(a - n0) / (n1 - n0).to_f, 0].max, 1].min, new_fx, new_imgs) if a >= n0
          a0, a1 = t_[:acc_out].map { |v| f.call(v) }
          acc.opacity = 255 * (1 - [[(a - a0) / (a1 - a0).to_f, 0].max, 1].min)
        end
        frame += 1
        busy = !@pftr[:swapped] || acc.opacity > 0 || parts.any? { |p| p[:spr].visible } ||
               flakes.any? { |p| p[:spr].visible } ||
               bands.any? { |b| b && (!b[:gone] || !b[:lt] || !b[:lt_gone]) }
        break if !busy || frame > last
        @scene.wait
      end
      prismfall_tr_fade(1, new_fx, new_imgs) if new_fx
    end

    # Rebuild the room for the new field without disposing the transition's own sprites.
    def prismfall_staged_swap
      mine = {}
      @sprites.keys.each { |k| mine[k] = @sprites.delete(k) if k.start_with?("pfimg_tr", "pftr_") }
      data = @pftr[:data]
      @data = data.clone
      self.refresh(data)
      mine.each do |k, s|
        @sprites[k] = s
        @data[k] = { :flat => true } if k.include?("img")
      end
      @pftr[:swapped] = true
    end

    def prismfall_staged_cleanup
      (@sprites.keys.select { |k| k.start_with?("pfimg_tr", "pftr_") }).each do |k|
        s = @sprites.delete(k)
        @data.delete(k) if @data
        next if !s || s.disposed?
        s.bitmap.dispose if s.bitmap && !s.bitmap.disposed? && !k.start_with?("pftr_p")   # particles share sheets
        s.dispose
      end
      (@pftr && @pftr[:sheets] || {}).each_value { |bmp, _c| bmp.dispose if bmp && !bmp.disposed? }
      @pf_fade = nil
      @pftr = nil
    end

    #---------------------------------------------------------------------------
    # helpers
    #---------------------------------------------------------------------------
    # HD-canvas layer drawn exactly over the room (a flat "img" key: EBDX zooms it with the room on both axes).
    def prismfall_tr_canvas(key, bmp, z, inv)
      spr = Sprite.new(@viewport)
      spr.default!
      spr.bitmap = bmp
      spr.ox = 0; spr.oy = 0; spr.ex = 0; spr.ey = 0
      spr.zx = inv; spr.zy = inv
      spr.z = z + @pftr_zoff
      @sprites[key] = spr
      @data[key] = { :flat => true }
      return spr
    end

    # A finished transition layer leaves the room (and frees its bitmap) at once.
    def prismfall_tr_drop(key)
      s = @sprites.delete(key)
      @data.delete(key) if @data
      return if !s || s.disposed?
      s.bitmap.dispose if s.bitmap && !s.bitmap.disposed?
      s.dispose
    end

    def prismfall_tr_sprite(key, path, z, pt, blend)
      spr = Sprite.new(@viewport)
      spr.default!
      spr.bitmap = Bitmap.new(pbResolveBitmap(path))
      spr.ox = spr.bitmap.width / 2
      spr.oy = spr.bitmap.height / 2
      spr.ex = pt[0]; spr.ey = pt[1]
      spr.z = z + @pftr_zoff
      spr.blend_type = blend
      spr.opacity = 0
      @sprites[key] = spr
      return spr
    end

    # Particle behaviours (room units per frame): :steam (rises and swells), :smoke (darker, slower, bigger),
    # :spray (thrown up, falls back), :flame (licks up in place, animated, dies down).
    PFTR_PARTICLES = {
      :steam => { :life => 56, :vy => [0.22, 0.25], :s0 => [1.0, 0.6], :grow => 1.3, :peak => [150, 95] },
      :smoke => { :life => 74, :vy => [0.28, 0.3], :s0 => [1.0, 0.7], :grow => 1.9, :peak => [150, 100] },
      :spray => { :life => 26, :vy => [-2.4, -1.4], :s0 => [0.8, 0.5], :grow => 0.2, :peak => [230, 170] },
      :flame => { :life => 34, :vy => [0.1, 0.08], :s0 => [0.85, 0.45], :grow => 0, :peak => [255, 235] }
    }

    def prismfall_tr_particle(kind, pt, inv, born, burst = false)
      spec = PFTR_PARTICLES[kind] || PFTR_PARTICLES[:steam]
      bmp, cells = @pftr[:sheets][kind] || @pftr[:sheets][:steam] || @pftr[:sheets].values.first
      spr = Sprite.new(@viewport)
      spr.default!
      spr.bitmap = bmp
      cw = bmp.width / cells
      spr.src_rect.set(kind == :flame ? 0 : cw * rand(cells), 0, cw, bmp.height)
      spr.ox = cw / 2
      spr.oy = (kind == :spray) ? bmp.height / 2 : bmp.height - 4
      jitter = burst ? 26 : 15
      spr.ex = pt[0] + rand(jitter) - jitter / 2
      spr.ey = pt[1] + rand(burst ? 9 : 5) - (burst ? 4 : 2)
      front = spr.ey > 250                       # nearer than the player's base: in front of the player, fainter
      spr.z = (front ? 24 : 8) + @pftr_zoff
      spr.opacity = 0
      spr.mirror = rand(2) == 0
      @sprites["pftr_p#{@pftr_n}"] = spr
      @pftr_n += 1
      vy = spec[:vy][0] + rand * spec[:vy][1]
      vy *= 1.25 if burst && kind == :spray
      return { :spr => spr, :kind => kind, :born => born, :x0 => spr.ex, :y0 => spr.ey, :vy => vy,
               :vx => (kind == :spray) ? (rand - 0.5) * (burst ? 2.4 : 1.4) : 0,
               :life => (spec[:life] * (0.85 + rand * 0.3)).round, :peak => spec[:peak][front ? 1 : 0],
               :s0 => spec[:s0][0] + rand * spec[:s0][1], :grow => spec[:grow], :cw => cw, :cells => cells,
               :phase => rand(cells) }
    end

    def prismfall_tr_update_particle(p, frame, inv, t_)
      spr = p[:spr]
      return if !spr.visible
      a = frame - p[:born]
      return if a < 0
      life = (p[:kind] == :steam) ? t_[:puff_life] : p[:life]
      if a >= life
        spr.visible = false
        return
      end
      q = a / life.to_f
      case p[:kind]
      when :spray
        spr.ex = p[:x0] + p[:vx] * a
        spr.ey = p[:y0] + p[:vy] * a + 0.09 * a * a
        spr.param = inv * p[:s0]
        spr.opacity = a < 3 ? p[:peak] * (a + 1) / 4.0 : p[:peak] * [(1 - q) / 0.5, 1].min
      when :flame
        spr.ey = p[:y0] - p[:vy] * a
        spr.src_rect.x = ((a / 3 + p[:phase]) % p[:cells]) * p[:cw]
        sc = q < 0.2 ? 0.45 + 2.75 * q : 1.0 - 0.85 * ((q - 0.2) / 0.8)**1.5
        spr.param = inv * p[:s0] * sc
        spr.opacity = p[:peak] * (q < 0.08 ? q / 0.08 : 1) * (q > 0.75 ? (1 - q) / 0.25 : 1)
      else                                       # steam, smoke
        spr.ey = p[:y0] - p[:vy] * a
        spr.param = inv * p[:s0] * (1 + p[:grow] * q)
        spr.opacity = q < 0.15 ? p[:peak] * q / 0.15 : p[:peak] * [(1 - q) / 0.6, 1].min
      end
    end

    # Ash flakes drifting down over the whole view (STAGED_TRANSITIONS :ash_fall).
    def prismfall_tr_flake(frame)
      bmp, cells = @pftr[:sheets][:ash]
      spr = Sprite.new(@viewport)
      spr.default!
      spr.bitmap = bmp
      cw = bmp.width / cells
      spr.src_rect.set(cw * rand(cells), 0, cw, bmp.height)
      spr.ox = cw / 2
      spr.oy = bmp.height / 2
      spr.ex = 60 + rand(270)
      spr.ey = 40 + rand(120)
      front = rand < 0.35
      spr.z = (front ? 24 : 8) + @pftr_zoff
      spr.opacity = 0
      @sprites["pftr_p#{@pftr_n}"] = spr
      @pftr_n += 1
      return { :spr => spr, :born => frame, :x0 => spr.ex, :y0 => spr.ey, :vy => 0.3 + rand * 0.45,
               :w => 0.04 + rand * 0.05, :ph => rand * 6.3, :life => 80 + rand(60), :peak => front ? 200 : 235,
               :s => front ? 1.6 : 1.0 }
    end

    def prismfall_tr_update_flake(p, frame, inv)
      spr = p[:spr]
      return if !spr.visible
      a = frame - p[:born]
      if a >= p[:life]
        spr.visible = false
        return
      end
      q = a / p[:life].to_f
      spr.ey = p[:y0] + p[:vy] * a
      spr.ex = p[:x0] + 3.0 * Math.sin(p[:ph] + a * p[:w])
      spr.param = inv * p[:s]
      spr.opacity = q < 0.12 ? p[:peak] * q / 0.12 : p[:peak] * [(1 - q) / 0.35, 1].min
    end

    def prismfall_tr_mix(a, b, t)
      t = [[t, 0].max, 1].min
      return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]
    end

    # particle keys, each with a random threshold: a fade level v shows the particles with threshold < v
    def prismfall_tr_fx_keys
      return (@pf_particles || []).map { |p| [p[:key], rand * 0.98 + 0.01] }
    end

    # EBDX image layers drawn above the reveal layer (z > 5): their own opacity, to fade
    def prismfall_tr_img_levels
      out = {}
      @sprites.each do |k, s|
        next if k == "img000" || k.start_with?("pfimg_tr", "pftr_") || !k.include?("img") || !s || s.disposed?
        next if s.z - @pftr_zoff <= 5
        out[k] = s.opacity
      end
      return out
    end

    def prismfall_tr_fade(v, fx, imgs)
      @pf_fade = v
      (fx || []).each do |key, th|
        s = @sprites[key]
        s.visible = v > th if s && !s.disposed?
      end
      (imgs || {}).each do |key, o|
        s = @sprites[key]
        s.opacity = o * v if s && !s.disposed?
      end
    end
  end
end
