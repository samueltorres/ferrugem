local palette = require("ferrugem.palette")

local function get_style()
  local name = vim.g.colors_name or "ferrugem"
  if name == "ferrugem-grass" then
    return "grass"
  elseif name == "ferrugem-rusty" then
    return "rusty"
  elseif name == "ferrugem-light" then
    return "light"
  end
  return "dark"
end

local c = palette.get(get_style())

return {
  normal = {
    a = { bg = c.accent, fg = c.cursor_fg, gui = "bold" },
    b = { bg = c.bg_secondary, fg = c.accent },
    c = { bg = c.bg_dark, fg = c.fg_default },
  },
  insert = {
    a = { bg = c.syn_method, fg = c.cursor_fg, gui = "bold" },
    b = { bg = c.bg_secondary, fg = c.syn_method },
  },
  command = {
    a = { bg = c.warning, fg = c.cursor_fg, gui = "bold" },
    b = { bg = c.bg_secondary, fg = c.warning },
  },
  visual = {
    a = { bg = c.syn_operator, fg = c.cursor_fg, gui = "bold" },
    b = { bg = c.bg_secondary, fg = c.syn_operator },
  },
  replace = {
    a = { bg = c.error, fg = c.cursor_fg, gui = "bold" },
    b = { bg = c.bg_secondary, fg = c.error },
  },
  terminal = {
    a = { bg = c.syn_type, fg = c.cursor_fg, gui = "bold" },
    b = { bg = c.bg_secondary, fg = c.syn_type },
  },
  inactive = {
    a = { bg = c.bg_dark, fg = c.fg_muted },
    b = { bg = c.bg_dark, fg = c.fg_muted },
    c = { bg = c.bg_dark, fg = c.fg_muted },
  },
}
