
Zeltix Plugin Library (.plugz)

The official plugin library and SDK for extending the Zeltix programming language. Build, load, and distribute modular runtime extensions using the native .plugz plugin format.

Overview

The Zeltix Plugin Library provides the core APIs, loader architecture, and CLI utilities required to extend Zeltix's compiler, syntax rules, and interactive console (zeltix_console). Every compiled or packaged extension uses the .plugz file extension for seamless runtime discovery.

Key Features

• Native .plugz Loader: Dynamically load and unload plugins at runtime without recompiling your Zeltix core.
• Console Command Hooks: Register custom commands and restricted actions directly into zeltix_console.
• Syntax & AST Extensions: Inject custom keywords, macros, and token rules into the Zeltix parser.
• Sandboxed Execution: Built-in permission manifests to control file system, network, and memory access.
