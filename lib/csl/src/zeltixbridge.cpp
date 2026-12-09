// zeltix_bridge.cpp
#include <iostream>
#include <string>
extern "C" {
    #include <lua.h>
    #include <lualib.h>
    #include <lauxlib.h>
}

class ZeltixDiagBridge {
private:
    lua_State* L;

public:
    ZeltixDiagBridge(const std::string& luaScript) {
        L = luaL_newstate();
        luaL_openlibs(L);
        if (luaL_dofile(L, luaScript.c_str()) != LUA_OK) {
            std::cerr << "\033[1;91m[BRIDGE FATAL]\033[0m " << lua_tostring(L, -1) << "\n";
        }
        lua_setglobal(L, "ZeltixDiag");
    }

    ~ZeltixDiagBridge() {
        if (L) lua_close(L);
    }

    // Called by Zeltix's `exec lua_rt::dispatch_diagnostic!`
    void dispatch(const std::string& level, const std::string& code,
                  const std::string& file, int line, const std::string& msg) {
        lua_getglobal(L, "ZeltixDiag");
        lua_getfield(L, -1, "report");

        lua_pushstring(L, level.c_str());
        lua_pushstring(L, code.c_str());
        lua_pushstring(L, file.c_str());
        lua_pushinteger(L, line);
        lua_pushstring(L, msg.c_str());

        if (lua_pcall(L, 5, 0, 0) != LUA_OK) {
            std::cerr << "\033[1;91m[LUA EXEC ERR]\033[0m " << lua_tostring(L, -1) << "\n";
            lua_pop(L, 1);
        }
        lua_pop(L, 1);
    }
};

int main() {
    ZeltixDiagBridge bridge("zeltix_diag.lua");

    // Simulated execution of diagnostics.zltx main()
    bridge.dispatch("WARN", "W014", "main.zltx", 18, "Unused plugin import 'std::net'");
    bridge.dispatch("ERR",  "E109", "main.zltx", 24, "Type mismatch: expected 'u32', found 'str'");

    return 0;
}
