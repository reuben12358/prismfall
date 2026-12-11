# Beauty Contest test

**23/23 checks passed.**

| | Check | Detail |
|---|---|---|
| PASS | 0.8 of the average is the target, the closest wins, everyone else loses a point (22, 31, 18, 40: 27.75 -> 22.2) | {:picks=>{:a=>22, :b=>31, :c=>18, :d=>40}, :average=>(111/4), :target=>(111/5), :invalid=>[], :winners=>[:a], :losers=>[:b, :c, :d], :exact=>false, :zero_hundred=>false, :penalty=>1} |
| PASS | A tie for closest: both win (8 and 12 around a target of 10) | {:picks=>{:a=>8, :b=>12, :c=>0, :d=>30}, :average=>(25/2), :target=>(10/1), :invalid=>[], :winners=>[:a, :b], :losers=>[:c, :d], :exact=>false, :zero_hundred=>false, :penalty=>1} |
| PASS | Duplicates: the same number twice is invalid, closest or not (20, 20, 50, 0: target 18; 0 wins, not 20) | [{:picks=>{:a=>20, :b=>20, :c=>50, :d=>0}, :average=>(45/2), :target=>(18/1), :invalid=>[:a, :b], :winners=>[:d], :losers=>[:a, :b, :c], :exact=>false, :zero_hundred=>false, :penalty=>1}, {:picks=>{:a |
| PASS | An exact hit doubles the losers' loss (8, 2, 20: target exactly 8), and only under its rule | [{:picks=>{:a=>8, :b=>2, :c=>20}, :average=>(10/1), :target=>(8/1), :invalid=>[], :winners=>[:a], :losers=>[:b, :c], :exact=>true, :zero_hundred=>false, :penalty=>2}, {:picks=>{:a=>8, :b=>2, :c=>20},  |
| PASS | Two left: if one chooses 0, the one who chooses 100 wins (without the rule, 0 is closer to 40) | [{:picks=>{:a=>0, :b=>100}, :average=>(50/1), :target=>(40/1), :invalid=>[], :winners=>[:b], :losers=>[:a], :exact=>false, :zero_hundred=>true, :penalty=>1}, {:picks=>{:a=>0, :b=>100}, :average=>(50/1 |
| PASS | The endgame triangle: 0 beats 1, 1 beats 100, 100 beats 0, 0 and 0: nobody | {"0 beats 1"=>true, "1 beats 100"=>true, "100 beats 0"=>true, "0 and 0: nobody"=>true} |
| PASS | A number outside 0-100 is refused | :raised |
| PASS | Numbers are written as people write them (40, 22.2, 27.75, 13.33) |  |
| PASS | Out at -10: Three, after ten rounds of losing; the first new rule (duplicates) joins | [[:R3], [:DUPLICATES], [:DUPLICATES]] |
| PASS | An exact hit before its rule costs the losers one point (round 11: 8, 2, 20) | {:picks=>{:player=>8, :R1=>2, :R2=>20}, :average=>(10/1), :target=>(8/1), :invalid=>[], :winners=>[:player], :losers=>[:R1, :R2], :exact=>false, :zero_hundred=>false, :penalty=>1, :rules=>[:DUPLICATES |
| PASS | Two knocked out: the exact-hit rule joins, and with two left the 0-100 rule | [20, [:EXACT_DOUBLE, :ZERO_HUNDRED], {:player=>-5, :R1=>-5, :R2=>-10, :R3=>-10}] |
| PASS | The last two: 100 beats 0, 1 beats 100, an exact hit (2 against 3: target 2) costs two, last one standing wins | [[{:player=>100, :R1=>0}, [:player], 1, {:player=>-5, :R1=>-6, :R2=>-10, :R3=>-10}], [{:player=>1, :R1=>100}, [:player], 1, {:player=>-5, :R1=>-7, :R2=>-10, :R3=>-10}], [{:player=>2, :R1=>3}, [:player |
| PASS | Three out in the same round: both rules join at once, and the last one standing wins | [10, [:R1, :R2, :R3], [:DUPLICATES, :EXACT_DOUBLE]] |
| PASS | Losing every round: out after 10 (Standard), after 13 on Casual (the rivals still go at -10) | [10, 13] |
| PASS | Every game ends (longest 24 rounds, the safety net is 120) with no error, every number 0-100 | [] |
| PASS | Watching the room wins most games (following the last target: 66.4%; one step under: 61.9%) | {["follows the last target", false]=>66.4, ["follows the last target", true]=>91.9, ["one step under the last target", false]=>61.9, ["one step under the last target", true]=>88.4, ["two steps under ( |
| PASS | The textbook 0 never wins against people (0.0%), nor does a nice number near 50 (0.0%); thinking like Dalia wins few (11.9%) | {["follows the last target", false]=>66.4, ["follows the last target", true]=>91.9, ["one step under the last target", false]=>61.9, ["one step under the last target", true]=>88.4, ["two steps under ( |
| PASS | Casual (three points of cushion) is easier for every strategy that can win | {["follows the last target", false]=>66.4, ["follows the last target", true]=>91.9, ["one step under the last target", false]=>61.9, ["one step under the last target", true]=>88.4, ["two steps under ( |
| PASS | The quest and its prize are registered (stub until Gemini places the room), the game it plays exists | {:trial=>:ZENITH, :title=>"The Beauty Contest", :giver=>"the Assessor", :map=>194, :where=>"the back room of the Prize Exchange floor (Lumen City, Council Ward)", :rank=>1, :points=>3, :rec_level=>26, |
| PASS | Choosing 100 every round loses (out after 10 rounds): the quest is taken, nothing is handed over | [{:id=>:ZE_EXCHANGE, :won=>false, :rounds=>10, :score=>-10, :knocked_out=>[:player, :DALIA]}, :active] |
| PASS | Following the room wins (17 rounds, 1 game(s)): the quest completes and Feebas joins with the Prism Scale | [{:id=>:ZE_EXCHANGE, :won=>true, :rounds=>17, :score=>-9, :knocked_out=>[:MOLL, :DALIA, :VEX]}, :done, [:PRISMSCALE, :ADAPTABILITY, 24]] |
| PASS | The host says the rules, every round's numbers and target, the knock-outs and every new rule (no narration boxes) |  |
| PASS | After the prize, the same table: a won game pays $5000 and counts the win; no second Feebas | [5000, 1] |
