import ghidra.app.script.GhidraScript;
import ghidra.app.decompiler.*;
import ghidra.program.model.listing.*;
import java.io.*;

public class Decomp extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] a = getScriptArgs();
        DecompInterface di = new DecompInterface();
        di.openProgram(currentProgram);
        try (PrintWriter pw = new PrintWriter(new FileWriter(a[0]))) {
            for (int i = 1; i < a.length; i++) {
                Function f = getFunctionContaining(toAddr(Long.decode(a[i])));
                if (f == null) {
                    disassemble(toAddr(Long.decode(a[i])));
                    f = createFunction(toAddr(Long.decode(a[i])), null);
                }
                pw.println("//==== " + a[i] + " -> " + (f == null ? "no function" : f.getName() + "@" + f.getEntryPoint()));
                if (f == null) continue;
                DecompileResults r = di.decompileFunction(f, 120, monitor);
                pw.println(r != null && r.decompileCompleted() ? r.getDecompiledFunction().getC() : "// failed");
            }
        }
        di.dispose();
    }
}
