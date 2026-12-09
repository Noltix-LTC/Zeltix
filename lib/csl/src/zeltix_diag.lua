-- zeltix_diag.lua
local Diag = {}

local COLORS = {
    ERR   = "\27[1;91m", -- Bright Bold Red
    WARN  = "\27[1;93m", -- Bright Bold Yellow
    FILE  = "\27[36m",   -- Cyan
    RESET = "\27[0m"
}

function Diag.report(level, code, file, line, msg)
    local color = COLORS[level] or COLORS.RESET
    local tag   = (level == "ERR") and "[✖ ERROR]" or "[⚠ WARNING]"

    local header = string.format("%s%s (%s)%s %s%s:%d%s",
        color, tag, code, COLORS.RESET,
        COLORS.FILE, file, line, COLORS.RESET
    )

    io.stderr:write(header .. "\n  └─> " .. color .. msg .. COLORS.RESET .. "\n\n")
    io.stderr:flush()
end

return Diag
