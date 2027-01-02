#===============================================================================
# The name plate (Cutscenes 013): who gets one, and where it goes.
#   PRISM_RUN_DIR=<private run copy> ruby tools/harness/run_nameplate.rb
#===============================================================================
Encoding.default_external = Encoding.default_internal = Encoding::UTF_8
load File.join(__dir__, "boot.rb")
Harness.new_game_state
$player.name = "Wren"
NP = Prismfall::NamePlate
fails = 0
ok = ->(name, cond) { puts "#{cond ? 'PASS' : 'FAIL'}   #{name}"; fails += 1 if !cond }
named = { "Juno: Hi." => ["Juno", "Hi."], "\\PN: ..." => ["Wren", "..."], "???: Who's there?" => ["???", "Who's there?"],
          "\\c[2]Gym Guide: Yo!" => ["Gym Guide", "\\c[2]Yo!"], "\\bDr. Solis: No." => ["Dr. Solis", "\\bNo."], "South Gate Watchman: Halt!" => ["South Gate Watchman", "Halt!"],
          "Woman at the Pool: ...Still pulling west." => ["Woman at the Pool", "...Still pulling west."], "Old Woman on bench: Eh?" => ["Old Woman on bench", "Eh?"],
          "Apprentice Hiro (Hint 1/3): Left." => ["Apprentice Hiro (Hint 1/3)", "Left."], "Rook, off-mic: Is it on?" => ["Rook, off-mic", "Is it on?"],
          "\\se[GUI sel buzzer]Roman: Oi." => ["Roman", "\\se[GUI sel buzzer]Oi."], "Behind the Door: Come back inside, Mina." => nil }
named["Behind the Door: Come back inside, Mina."] = nil
named.each { |t, want| ok.call("#{t.inspect} -> #{want.inspect}", NP.split(t) == want) }
["GAZETTE: STRADE WORKS TO REOPEN.", "PYLON 1 (Normal — Dorian): lit", "Magical Seed: raises Attack", "You got it: well done.", "It's 5:30 now.", "Locked. A tiny placard reads: BACK SOON.",
 "Bout 1/4: the Vanguard", "A brass plate: Founded 1702.", "Difficulty: Hard", "Nobody is here.", "Under the seeds: a key.", "Cue: thunder.", "Act Two: the storm."].each { |t| ok.call("no plate: #{t.inspect}", NP.split(t).nil?) }
Box = Struct.new(:x, :y, :width, :height)
low, top = Box.new(0, 288, 512, 96), Box.new(0, 0, 512, 96)
ok.call("no face: at the left end, on the box's top edge", NP.place(80, low, nil) == [12, 266])
ok.call("face on the left: just past it", NP.place(80, low, { :x => 0, :w => 128, :side => :left }) == [130, 266])
ok.call("face on the right: just before it", NP.place(80, low, { :x => 384, :w => 128, :side => :right }) == [302, 266])
ok.call("box at the top: under it", NP.place(80, top, nil) == [12, 88])
ok.call("a long name never runs off the box", NP.place(400, low, { :x => 0, :w => 128, :side => :left }) == [100, 266])
ok.call("014 still finds whose face it is (this wrapper is inside it)", Prismfall::Portrait.label_of("\\se[x]Juno: Hi.") == "juno")
puts(fails.zero? ? "ALL PASSED" : "#{fails} FAILED")
exit(fails.zero? ? 0 : 1)
