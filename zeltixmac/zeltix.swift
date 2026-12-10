import Foundation

#if !os(macOS)
#error("Zeltix runtime requires macOS")
#endif

enum ZeltixError: Error, CustomStringConvertible {
    case invalidExtension(String)
    case syntaxError(line: Int, message: String)
    case undefinedSymbol(String)
    case macroExpansionFailed(String)

    var description: String {
        switch self {
        case .invalidExtension(let file): return "[Zeltix Error] Expected .zltx file, got: \(file)"
        case .syntaxError(let line, let message): return "[Zeltix Syntax Error] Line \(line): \(message)"
        case .undefinedSymbol(let name): return "[Zeltix Runtime Error] Undefined symbol '\(name)'"
        case .macroExpansionFailed(let macro): return "[Zeltix Macro Error] Failed to expand '@\(macro)'"
        }
    }
}

enum ZeltixValue: CustomStringConvertible {
    case int(Int)
    case float(Double)
    case string(String)
    case bool(Bool)

    var description: String {
        switch self {
        case .int(let v): return "\(v)"
        case .float(let v): return "\(v)"
        case .string(let v): return v
        case .bool(let v): return "\(v)"
        }
    }
}

struct ZeltixMacro {
    let name: String
    let expansion: String
}

final class ZeltixMacRuntime {
    private var variables: [String: ZeltixValue] = [:]
    private var macros: [String: ZeltixMacro] = [:]

    init() {
        let host = Host.current().localizedName ?? "Mac"
        let arch = ProcessInfo.processInfo.machineArch ?? "arm64"
        macros["MAC_HOST"] = ZeltixMacro(name: "MAC_HOST", expansion: "\"\(host)\"")
        macros["MAC_ARCH"] = ZeltixMacro(name: "MAC_ARCH", expansion: "\"\(arch)\"")
    }

    func executeFile(at path: String) throws {
        guard path.hasSuffix(".zltx") else { throw ZeltixError.invalidExtension(path) }
        try execute(source: try String(contentsOfFile: path, encoding: .utf8))
    }

    func execute(source: String) throws {
        for (index, rawLine) in source.components(separatedBy: .newlines).enumerated() {
            let line = rawLine.trimmingCharacters(in: .whitespaces)
            if line.isEmpty || line.hasPrefix("//") { continue }
            let expanded = try expandMacros(in: line)
            try evaluate(statement: expanded, line: index + 1)
        }
    }

    private func expandMacros(in text: String) throws -> String {
        var result = text
        for (name, macro) in macros {
            result = result.replacingOccurrences(of: "@\(name)", with: macro.expansion)
        }
        if result.contains("@") && !result.contains("\"") {
            throw ZeltixError.macroExpansionFailed(result)
        }
        return result
    }

    private func evaluate(statement: String, line: Int) throws {
        if statement.hasPrefix("macro ") {
            let parts = statement.dropFirst(6).split(separator: "=", maxSplits: 1).map { $0.trimmingCharacters(in: .whitespaces) }
            guard parts.count == 2 else { throw ZeltixError.syntaxError(line: line, message: "Invalid macro") }
            macros[parts[0]] = ZeltixMacro(name: parts[0], expansion: parts[1])
        } else if statement.hasPrefix("let ") {
            let parts = statement.dropFirst(4).split(separator: "=", maxSplits: 1).map { $0.trimmingCharacters(in: .whitespaces) }
            guard parts.count == 2 else { throw ZeltixError.syntaxError(line: line, message: "Invalid binding") }
            variables[parts[0]] = try parseLiteral(parts[1])
        } else if statement.hasPrefix("emit ") {
            let expr = String(statement.dropFirst(5)).trimmingCharacters(in: .whitespaces)
            let value = variables[expr] ?? (try parseLiteral(expr))
            print("[Zeltix -> macOS] \(value)")
        } else {
            throw ZeltixError.syntaxError(line: line, message: "Unknown instruction '\(statement)'")
        }
    }

    private func parseLiteral(_ token: String) throws -> ZeltixValue {
        if token.hasPrefix("\"") && token.hasSuffix("\"") && token.count >= 2 {
            return .string(String(token.dropFirst().dropLast()))
        } else if let intVal = Int(token) {
            return .int(intVal)
        } else if let doubleVal = Double(token) {
            return .float(doubleVal)
        } else if token == "true" || token == "false" {
            return .bool(token == "true")
        }
        throw ZeltixError.undefinedSymbol(token)
    }
}

extension ProcessInfo {
    var machineArch: String? {
        var sysinfo = utsname()
        uname(&sysinfo)
        return withUnsafePointer(to: &sysinfo.machine) {
            $0.withMemoryRebound(to: CChar.self, capacity: 1) { String(validatingUTF8: $0) }
        }
    }
}

let runtime = ZeltixMacRuntime()
do {
    if CommandLine.arguments.count > 1 {
        try runtime.executeFile(at: CommandLine.arguments[1])
    } else {
        try runtime.execute(source: "emit @MAC_ARCH")
    }
} catch {
    fputs("\(error)\n", stderr)
    exit(1)
}

