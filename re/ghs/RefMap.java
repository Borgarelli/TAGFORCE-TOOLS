import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.*;
import ghidra.program.model.listing.*;
import ghidra.program.model.symbol.*;
import java.io.*;

public class RefMap extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] a = getScriptArgs();
        try (PrintWriter pw = new PrintWriter(new FileWriter(a[0]))) {
            for (int i = 1; i < a.length; i++) {
                Address t = toAddr(Long.decode(a[i]));
                StringBuilder sb = new StringBuilder();
                int n = 0;
                for (Reference r : getReferencesTo(t)) {
                    Function f = getFunctionContaining(r.getFromAddress());
                    sb.append(" ").append(r.getFromAddress()).append("@").append(f == null ? "?" : f.getEntryPoint());
                    n++;
                }
                pw.println(a[i] + " refs=" + n + sb);
            }
            Function bs = getFunctionAt(toAddr(0x4daba8));
            pw.println("#### callers of " + bs);
            for (Reference r : getReferencesTo(toAddr(0x4daba8))) {
                Function f = getFunctionContaining(r.getFromAddress());
                pw.println("call " + r.getFromAddress() + " in " + (f == null ? "?" : f.getEntryPoint()));
            }
        }
    }
}
