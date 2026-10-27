import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.*;
import ghidra.program.model.address.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.*;
import java.io.*;
import java.util.*;

public class TableUsers extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] args = getScriptArgs();
        String out = args[0];
        DecompInterface di = new DecompInterface();
        di.openProgram(currentProgram);
        Set<Function> done = new LinkedHashSet<>();
        try (PrintWriter pw = new PrintWriter(new FileWriter(out))) {
            pw.println("imagebase " + currentProgram.getImageBase());
            for (int i = 1; i < args.length; i++) {
                Address target = currentProgram.getImageBase().add(Long.decode(args[i]));
                pw.println("######## refs to " + target);
                for (Reference r : getReferencesTo(target)) {
                    Function f = getFunctionContaining(r.getFromAddress());
                    pw.println("  from " + r.getFromAddress() + " in " + (f == null ? "?" : f.getName() + "@" + f.getEntryPoint()));
                    if (f != null) done.add(f);
                }
            }
            for (Function f : done) {
                pw.println("//==== " + f.getEntryPoint() + " " + f.getName());
                DecompileResults r = di.decompileFunction(f, 120, monitor);
                pw.println(r != null && r.decompileCompleted() ? r.getDecompiledFunction().getC() : "// failed");
            }
        }
        di.dispose();
    }
}
