local palette = require("ferrugem.palette")
local theme = require("ferrugem.theme")

local M = {}

---@class FerrugemConfig
---@field style? "dark" | "grass" | "rusty" | "light"
---@field transparent? boolean
---@field terminal_colors? boolean
---@field styles? table<string, table>
---@field on_colors? fun(colors: table)
---@field on_highlights? fun(highlights: table, colors: table)
M.defaults = {
  style = "dark",
  transparent = false,
  terminal_colors = true,
  styles = {
    comments = { italic = true },
    keywords = { italic = false },
    functions = {},
    variables = {},
    parameters = { italic = true },
    sidebars = "dark",
    floats = "dark",
  },
  on_colors = function(_colors) end,
  on_highlights = function(_highlights, _colors) end,
}

M.config = vim.deepcopy(M.defaults)

---@param opts? FerrugemConfig
function M.setup(opts)
  M.config = vim.tbl_deep_extend("force", {}, M.defaults, opts or {})
end

---@param opts? { style?: string }
function M.load(opts)
  local explicit_style = opts and opts.style or nil
  local cfg = vim.tbl_deep_extend("force", {}, M.config, opts or {})
  local style = explicit_style
  if not style then
    if vim.o.background == "light" and cfg.style ~= "light" then
      style = "light"
    else
      style = cfg.style or "dark"
    end
  end
  local colors = palette.get(style)

  if cfg.on_colors then
    cfg.on_colors(colors)
  end

  if vim.g.colors_name then
    vim.cmd("hi clear")
  end

  vim.o.termguicolors = true
  vim.o.background = colors.appearance == "light" and "light" or "dark"
  vim.g.colors_name = style == "dark" and "ferrugem" or ("ferrugem-" .. style)

  local highlights = theme.build(colors, cfg)

  if cfg.on_highlights then
    cfg.on_highlights(highlights, colors)
  end

  for group, hl in pairs(highlights) do
    vim.api.nvim_set_hl(0, group, hl)
  end

  if cfg.terminal_colors and colors.ansi then
    for i, hex in ipairs(colors.ansi) do
      vim.g["terminal_color_" .. (i - 1)] = hex
    end
  end
end

return M
