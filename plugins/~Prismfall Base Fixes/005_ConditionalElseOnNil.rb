#===============================================================================
# Prismfall base fix 005: a Conditional Branch whose script returns nil runs its Else.
#
# Essentials v21.1 stores a script condition's raw result in @branch and runs the Else branch only when it is exactly
# `false` (Interpreter#command_411). A script that returns nil -- `pfm_get(:flag)` on a flag nobody has set yet, a
# hash lookup, a method with no explicit return -- therefore ran NEITHER branch. Found the hard way on five chapters
# (Ch4's K2 intro skipped and the Night looped, Ch6's Sahar scene skipped, Ch11's ice-fall autorun soft-locked): every
# first-time/else page silently did nothing.
#
# command_111 deletes the key when the condition is true, so "key present and falsy" is exactly "the condition was not
# met". That now runs the Else. A true condition, choice branches and loops are untouched.
#===============================================================================
class Interpreter
  alias prismfall_else_on_nil_command_411 command_411 unless method_defined?(:prismfall_else_on_nil_command_411)

  def command_411
    indent = @list[@index].indent
    if @branch.key?(indent) && !@branch[indent]
      @branch.delete(indent)
      return true
    end
    return command_skip
  end
end
