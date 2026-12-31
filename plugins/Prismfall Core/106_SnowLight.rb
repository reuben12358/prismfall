#===============================================================================
# Prismfall Core - 106 Snow light (Claude, 2026-12-31)
#-------------------------------------------------------------------------------
# Falling snow lightens the whole screen in Essentials (up to 30 of 255 on every colour, a blizzard up to 45), which is for
# green maps with a flurry on them. Ours are white already: with it on, the road through Frostwick Pass all but disappeared
# into the snow beside it. Snow light here is a shade blue and a shade dim, and a blizzard whitens a third as much as it did.
#===============================================================================
{ :Snow     => proc { |strength| next Tone.new(-strength / 8, -strength / 10, strength / 10, 0) },
  :Blizzard => proc { |strength| next Tone.new(strength / 4, strength / 4, strength / 4, 0) } }.each do |id, light|
  GameData::Weather.get(id).instance_variable_set(:@tone_proc, light) if GameData::Weather.exists?(id)
end
