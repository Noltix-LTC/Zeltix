/ Zeltix macOS Runtime Configuration (zeltix.k)
lang: `zeltix
ext: ".zltx"
platform: `macos
swift_bin: "/usr/bin/swift"
runtime: "ZeltixRuntime.swift"
entry: "main.zltx"

/ Execution pipeline command
run: {[file] `0:"Running Zeltix on macOS: ",file; :swift_bin," ",runtime," ",file}

/ Trigger execution
run[entry]
