/// Zeltix Console Diagnostics Module
plugz std::console;
plugz bridge::lua_rt;

@runtime(backend = "cpp_lua")
module Diagnostics {
    struct Issue {
        level: str,
        code: str,
        file: str,
        line: u32,
        msg: str
    }

    pub fn emit_warn(code: str, file: str, line: u32, msg: str) -> void {
        let issue = Issue { level: "WARN", code: code, file: file, line: line, msg: msg };
        exec lua_rt::dispatch_diagnostic!(issue.level, issue.code, issue.file, issue.line, issue.msg);
    }

    pub fn emit_err(code: str, file: str, line: u32, msg: str) -> void {
        let issue = Issue { level: "ERR", code: code, file: file, line: line, msg: msg };
        exec lua_rt::dispatch_diagnostic!(issue.level, issue.code, issue.file, issue.line, issue.msg);
    }
}

@entry
fn main() -> i32 {
    Diagnostics::emit_warn("W014", "main.zltx", 18, "Unused plugin import 'std::net'");
    Diagnostics::emit_err("E109", "main.zltx", 24, "Type mismatch: expected 'u32', found 'str'");
    return 0;
}
