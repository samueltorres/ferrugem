local M = {}

local function style_hl(base, extra)
  return vim.tbl_extend("force", base, extra or {})
end

function M.build(c, cfg)
  local bg = cfg.transparent and c.none or c.bg
  local bg_sidebar = cfg.transparent and c.none
    or (cfg.styles.sidebars == "dark" and c.bg_dark or c.bg)
  local bg_float = cfg.transparent and c.none
    or (cfg.styles.floats == "dark" and c.bg_raise or c.bg)

  local hl = {
    -- -----------------------------------------------------------------------
    -- Core Editor UI
    -- -----------------------------------------------------------------------
    Normal = { fg = c.fg, bg = bg },
    NormalNC = { fg = c.fg, bg = bg },
    NormalSB = { fg = c.fg_default, bg = bg_sidebar },
    NormalFloat = { fg = c.fg, bg = bg_float },
    FloatBorder = { fg = c.border, bg = bg_float },
    FloatTitle = { fg = c.accent, bg = bg_float, bold = true },

    Cursor = { fg = c.cursor_fg, bg = c.cursor },
    lCursor = { fg = c.cursor_fg, bg = c.cursor },
    CursorIM = { fg = c.cursor_fg, bg = c.cursor },
    TermCursor = { fg = c.cursor_fg, bg = c.cursor },
    TermCursorNC = { fg = c.bg, bg = c.fg_muted },

    CursorLine = { bg = c.bg_secondary },
    CursorColumn = { bg = c.bg_secondary },
    ColorColumn = { bg = c.bg_raise },

    LineNr = { fg = c.fg_gutter },
    LineNrAbove = { fg = c.fg_gutter },
    LineNrBelow = { fg = c.fg_gutter },
    CursorLineNr = { fg = c.accent, bold = true },
    SignColumn = { fg = c.fg_gutter, bg = bg },
    SignColumnSB = { fg = c.fg_gutter, bg = bg_sidebar },
    FoldColumn = { fg = c.fg_subtle, bg = bg },
    Folded = { fg = c.fg_secondary, bg = c.bg_raise },

    VertSplit = { fg = c.border },
    WinSeparator = { fg = c.border, bold = false },
    WinBar = { fg = c.fg_secondary, bg = bg },
    WinBarNC = { fg = c.fg_muted, bg = bg },

    StatusLine = { fg = c.fg_default, bg = c.bg_dark },
    StatusLineNC = { fg = c.fg_muted, bg = c.bg_dark },
    TabLine = { fg = c.fg_muted, bg = c.bg_dark },
    TabLineFill = { bg = c.bg_dark },
    TabLineSel = { fg = c.accent, bg = c.bg, bold = true },

    Pmenu = { fg = c.fg, bg = c.bg_raise },
    PmenuSel = { fg = c.fg_raise, bg = c.accent_bg_hover, bold = true },
    PmenuSbar = { bg = c.bg_secondary },
    PmenuThumb = { bg = c.border_raise },
    PmenuMatch = { fg = c.accent, bold = true },
    PmenuMatchSel = { fg = c.accent_bright, bold = true },

    Visual = { bg = c.bg_visual },
    VisualNOS = { bg = c.bg_visual },
    Search = { fg = c.fg_raise, bg = c.bg_search },
    IncSearch = { fg = c.cursor_fg, bg = c.bg_incsearch, bold = true },
    CurSearch = { fg = c.cursor_fg, bg = c.bg_incsearch, bold = true },
    Substitute = { fg = c.cursor_fg, bg = c.error, bold = true },

    MatchParen = { fg = c.accent_bright, bg = c.accent_bg, bold = true },
    NonText = { fg = c.fg_subtle },
    Whitespace = { fg = c.border_subtle },
    SpecialKey = { fg = c.fg_subtle },
    EndOfBuffer = { fg = c.bg_raise },
    Conceal = { fg = c.fg_muted },
    Directory = { fg = c.syn_function },
    Title = { fg = c.accent, bold = true },
    Question = { fg = c.accent },
    MoreMsg = { fg = c.accent },
    ModeMsg = { fg = c.fg_default, bold = true },
    MsgArea = { fg = c.fg_default },
    ErrorMsg = { fg = c.error, bold = true },
    WarningMsg = { fg = c.warning, bold = true },
    QuickFixLine = { bg = c.bg_visual, bold = true },
    WildMenu = { bg = c.bg_visual },

    SpellBad = { sp = c.error, undercurl = true },
    SpellCap = { sp = c.warning, undercurl = true },
    SpellLocal = { sp = c.info, undercurl = true },
    SpellRare = { sp = c.hint, undercurl = true },

    -- Diff
    DiffAdd = { bg = c.git.diff_add },
    DiffChange = { bg = c.git.diff_change },
    DiffDelete = { bg = c.git.diff_delete },
    DiffText = { bg = c.git.diff_text },
    diffAdded = { fg = c.git.add },
    diffRemoved = { fg = c.git.delete },
    diffChanged = { fg = c.git.change },
    diffOldFile = { fg = c.warning },
    diffNewFile = { fg = c.accent },
    diffFile = { fg = c.syn_function },
    diffLine = { fg = c.fg_muted },
    diffIndexLine = { fg = c.syn_keyword },

    -- -----------------------------------------------------------------------
    -- Standard Vim Syntax
    -- -----------------------------------------------------------------------
    Comment = style_hl({ fg = c.syn_comment }, cfg.styles.comments),
    Constant = { fg = c.syn_constant },
    String = { fg = c.syn_string },
    Character = { fg = c.syn_string },
    Number = { fg = c.syn_number },
    Boolean = { fg = c.syn_constant },
    Float = { fg = c.syn_number },

    Identifier = style_hl({ fg = c.fg }, cfg.styles.variables),
    Function = style_hl({ fg = c.syn_function }, cfg.styles.functions),

    Statement = style_hl({ fg = c.syn_keyword }, cfg.styles.keywords),
    Conditional = style_hl({ fg = c.syn_keyword }, cfg.styles.keywords),
    Repeat = style_hl({ fg = c.syn_keyword }, cfg.styles.keywords),
    Label = { fg = c.accent },
    Operator = { fg = c.syn_operator },
    Keyword = style_hl({ fg = c.syn_keyword }, cfg.styles.keywords),
    Exception = style_hl({ fg = c.syn_keyword }, cfg.styles.keywords),

    PreProc = { fg = c.syn_operator },
    Include = { fg = c.syn_keyword },
    Define = { fg = c.syn_keyword },
    Macro = { fg = c.syn_builtin },
    PreCondit = { fg = c.syn_operator },

    Type = { fg = c.syn_type },
    StorageClass = { fg = c.syn_keyword },
    Structure = { fg = c.syn_type },
    Typedef = { fg = c.syn_type },

    Special = { fg = c.syn_builtin },
    SpecialChar = { fg = c.syn_string_escape },
    Tag = { fg = c.syn_tag },
    Delimiter = { fg = c.syn_punctuation },
    SpecialComment = { fg = c.fg_secondary, italic = true },
    Debug = { fg = c.warning },

    Underlined = { underline = true },
    Bold = { bold = true },
    Italic = { italic = true },
    Ignore = { fg = c.fg_subtle },
    Error = { fg = c.error },
    Todo = { fg = c.cursor_fg, bg = c.warning, bold = true },

    -- -----------------------------------------------------------------------
    -- Treesitter (@*)
    -- -----------------------------------------------------------------------
    ["@comment"] = { link = "Comment" },
    ["@comment.documentation"] = { fg = c.fg_secondary, italic = true },
    ["@comment.error"] = { fg = c.error, bold = true },
    ["@comment.warning"] = { fg = c.warning, bold = true },
    ["@comment.todo"] = { fg = c.cursor_fg, bg = c.accent, bold = true },
    ["@comment.note"] = { fg = c.info, bold = true },

    ["@constant"] = { fg = c.syn_constant },
    ["@constant.builtin"] = { fg = c.syn_builtin },
    ["@constant.macro"] = { fg = c.syn_constant },

    ["@string"] = { fg = c.syn_string },
    ["@string.documentation"] = { fg = c.syn_string },
    ["@string.escape"] = { fg = c.syn_string_escape },
    ["@string.regexp"] = { fg = c.syn_string_escape },
    ["@string.special"] = { fg = c.accent },
    ["@string.special.symbol"] = { fg = c.syn_builtin },
    ["@string.special.url"] = { fg = c.syn_method, underline = true },
    ["@character"] = { fg = c.syn_string },
    ["@character.special"] = { fg = c.syn_string_escape },

    ["@boolean"] = { fg = c.syn_constant },
    ["@number"] = { fg = c.syn_number },
    ["@number.float"] = { fg = c.syn_number },

    ["@variable"] = style_hl({ fg = c.fg }, cfg.styles.variables),
    ["@variable.builtin"] = { fg = c.syn_builtin },
    ["@variable.parameter"] = style_hl({ fg = c.syn_parameter }, cfg.styles.parameters),
    ["@variable.parameter.builtin"] = { fg = c.syn_builtin },
    ["@variable.member"] = { fg = c.syn_property },

    ["@property"] = { fg = c.syn_property },
    ["@attribute"] = { fg = c.syn_constant },
    ["@attribute.builtin"] = { fg = c.syn_builtin },

    ["@function"] = style_hl({ fg = c.syn_function }, cfg.styles.functions),
    ["@function.builtin"] = { fg = c.syn_builtin },
    ["@function.call"] = { fg = c.syn_function },
    ["@function.macro"] = { fg = c.syn_builtin },
    ["@function.method"] = { fg = c.syn_method },
    ["@function.method.call"] = { fg = c.syn_method },
    ["@constructor"] = { fg = c.syn_type },

    ["@keyword"] = style_hl({ fg = c.syn_keyword }, cfg.styles.keywords),
    ["@keyword.coroutine"] = { fg = c.syn_keyword },
    ["@keyword.function"] = style_hl({ fg = c.syn_keyword }, cfg.styles.keywords),
    ["@keyword.operator"] = { fg = c.syn_operator },
    ["@keyword.import"] = { fg = c.syn_keyword },
    ["@keyword.type"] = { fg = c.syn_keyword },
    ["@keyword.modifier"] = { fg = c.syn_keyword },
    ["@keyword.repeat"] = { fg = c.syn_keyword },
    ["@keyword.return"] = { fg = c.syn_keyword },
    ["@keyword.exception"] = { fg = c.syn_tag },
    ["@keyword.conditional"] = { fg = c.syn_keyword },
    ["@keyword.directive"] = { fg = c.syn_operator },

    ["@operator"] = { fg = c.syn_operator },
    ["@punctuation.delimiter"] = { fg = c.syn_punctuation },
    ["@punctuation.bracket"] = { fg = c.syn_punctuation },
    ["@punctuation.special"] = { fg = c.syn_operator },

    ["@type"] = { fg = c.syn_type },
    ["@type.builtin"] = { fg = c.syn_type },
    ["@type.definition"] = { fg = c.syn_type },
    ["@module"] = { fg = c.syn_property },
    ["@module.builtin"] = { fg = c.syn_builtin },
    ["@label"] = { fg = c.accent },

    ["@tag"] = { fg = c.syn_tag },
    ["@tag.builtin"] = { fg = c.syn_tag },
    ["@tag.attribute"] = { fg = c.syn_constant },
    ["@tag.delimiter"] = { fg = c.syn_punctuation },

    ["@markup.strong"] = { fg = c.fg_raise, bold = true },
    ["@markup.italic"] = { fg = c.fg, italic = true },
    ["@markup.strikethrough"] = { fg = c.fg_muted, strikethrough = true },
    ["@markup.underline"] = { underline = true },
    ["@markup.heading"] = { fg = c.accent, bold = true },
    ["@markup.heading.1"] = { fg = c.accent, bold = true },
    ["@markup.heading.2"] = { fg = c.syn_function, bold = true },
    ["@markup.heading.3"] = { fg = c.syn_keyword, bold = true },
    ["@markup.heading.4"] = { fg = c.syn_constant, bold = true },
    ["@markup.heading.5"] = { fg = c.syn_type, bold = true },
    ["@markup.heading.6"] = { fg = c.syn_builtin, bold = true },
    ["@markup.quote"] = { fg = c.fg_secondary, italic = true },
    ["@markup.math"] = { fg = c.syn_number },
    ["@markup.link"] = { fg = c.accent },
    ["@markup.link.label"] = { fg = c.accent_bright },
    ["@markup.link.url"] = { fg = c.syn_method, underline = true },
    ["@markup.raw"] = { fg = c.syn_string },
    ["@markup.raw.block"] = { fg = c.fg_default },
    ["@markup.list"] = { fg = c.accent },
    ["@markup.list.checked"] = { fg = c.accent },
    ["@markup.list.unchecked"] = { fg = c.fg_muted },

    ["@diff.plus"] = { fg = c.git.add },
    ["@diff.minus"] = { fg = c.git.delete },
    ["@diff.delta"] = { fg = c.git.change },

    -- -----------------------------------------------------------------------
    -- LSP & Diagnostics
    -- -----------------------------------------------------------------------
    LspReferenceText = { bg = c.bg_highlight },
    LspReferenceRead = { bg = c.bg_highlight },
    LspReferenceWrite = { bg = c.accent_bg },
    LspSignatureActiveParameter = { fg = c.accent_bright, bg = c.accent_bg, bold = true },
    LspCodeLens = { fg = c.fg_muted },
    LspInlayHint = { fg = c.fg_muted, bg = c.bg_raise, italic = true },
    LspInfoBorder = { fg = c.border, bg = bg_float },

    ["@lsp.type.boolean"] = { link = "@boolean" },
    ["@lsp.type.builtinType"] = { link = "@type.builtin" },
    ["@lsp.type.comment"] = { link = "@comment" },
    ["@lsp.type.decorator"] = { link = "@attribute" },
    ["@lsp.type.enum"] = { link = "@type" },
    ["@lsp.type.enumMember"] = { link = "@constant" },
    ["@lsp.type.function"] = { link = "@function" },
    ["@lsp.type.interface"] = { link = "@type" },
    ["@lsp.type.keyword"] = { link = "@keyword" },
    ["@lsp.type.macro"] = { link = "@function.macro" },
    ["@lsp.type.method"] = { link = "@function.method" },
    ["@lsp.type.namespace"] = { link = "@module" },
    ["@lsp.type.number"] = { link = "@number" },
    ["@lsp.type.operator"] = { link = "@operator" },
    ["@lsp.type.parameter"] = { link = "@variable.parameter" },
    ["@lsp.type.property"] = { link = "@property" },
    ["@lsp.type.struct"] = { link = "@type" },
    ["@lsp.type.type"] = { link = "@type" },
    ["@lsp.type.typeParameter"] = { link = "@type" },
    ["@lsp.type.variable"] = {},
    ["@lsp.typemod.function.defaultLibrary"] = { link = "@function.builtin" },
    ["@lsp.typemod.variable.defaultLibrary"] = { link = "@variable.builtin" },
    ["@lsp.typemod.variable.readonly"] = { link = "@constant" },

    DiagnosticError = { fg = c.error },
    DiagnosticWarn = { fg = c.warning },
    DiagnosticInfo = { fg = c.info },
    DiagnosticHint = { fg = c.hint },
    DiagnosticOk = { fg = c.accent },
    DiagnosticUnnecessary = { fg = c.fg_subtle },
    DiagnosticVirtualTextError = { fg = c.error, bg = c.error_bg },
    DiagnosticVirtualTextWarn = { fg = c.warning, bg = c.warning_bg },
    DiagnosticVirtualTextInfo = { fg = c.info, bg = c.info_bg },
    DiagnosticVirtualTextHint = { fg = c.hint, bg = c.hint_bg },
    DiagnosticUnderlineError = { sp = c.error, undercurl = true },
    DiagnosticUnderlineWarn = { sp = c.warning, undercurl = true },
    DiagnosticUnderlineInfo = { sp = c.info, undercurl = true },
    DiagnosticUnderlineHint = { sp = c.hint, undercurl = true },

    -- -----------------------------------------------------------------------
    -- Popular Plugins (Tokyo Night parity)
    -- -----------------------------------------------------------------------
    -- GitSigns
    GitSignsAdd = { fg = c.git.add },
    GitSignsChange = { fg = c.git.change },
    GitSignsDelete = { fg = c.git.delete },
    GitSignsCurrentLineBlame = { fg = c.fg_muted, italic = true },

    -- Telescope
    TelescopeNormal = { fg = c.fg, bg = bg_float },
    TelescopeBorder = { fg = c.border, bg = bg_float },
    TelescopeTitle = { fg = c.accent, bg = bg_float, bold = true },
    TelescopePromptNormal = { fg = c.fg_raise, bg = c.bg_secondary },
    TelescopePromptBorder = { fg = c.accent_dim, bg = c.bg_secondary },
    TelescopePromptTitle = { fg = c.cursor_fg, bg = c.accent, bold = true },
    TelescopePromptPrefix = { fg = c.accent },
    TelescopeSelection = { fg = c.fg_raise, bg = c.accent_bg_hover, bold = true },
    TelescopeSelectionCaret = { fg = c.accent, bg = c.accent_bg_hover },
    TelescopeMatching = { fg = c.accent_bright, bold = true },

    -- Neo-tree & NvimTree
    NeoTreeNormal = { fg = c.fg_default, bg = bg_sidebar },
    NeoTreeNormalNC = { fg = c.fg_default, bg = bg_sidebar },
    NeoTreeDirectoryName = { fg = c.fg },
    NeoTreeDirectoryIcon = { fg = c.accent },
    NeoTreeRootName = { fg = c.accent, bold = true },
    NeoTreeGitAdded = { fg = c.git.add },
    NeoTreeGitModified = { fg = c.git.change },
    NeoTreeGitDeleted = { fg = c.git.delete },
    NeoTreeGitUntracked = { fg = c.warning },
    NeoTreeIndentMarker = { fg = c.border_subtle },

    NvimTreeNormal = { fg = c.fg_default, bg = bg_sidebar },
    NvimTreeNormalNC = { fg = c.fg_default, bg = bg_sidebar },
    NvimTreeFolderIcon = { fg = c.accent },
    NvimTreeRootFolder = { fg = c.accent, bold = true },
    NvimTreeGitNew = { fg = c.git.add },
    NvimTreeGitDirty = { fg = c.git.change },
    NvimTreeGitDeleted = { fg = c.git.delete },

    -- Lazy.nvim
    LazyProgressDone = { fg = c.accent, bold = true },
    LazyProgressTodo = { fg = c.fg_subtle },
    LazyButtonActive = { fg = c.cursor_fg, bg = c.accent, bold = true },
    LazyH1 = { fg = c.cursor_fg, bg = c.accent, bold = true },

    -- Blink.cmp & Nvim-cmp
    BlinkCmpMenu = { fg = c.fg, bg = c.bg_raise },
    BlinkCmpMenuBorder = { fg = c.border, bg = c.bg_raise },
    BlinkCmpMenuSelection = { fg = c.fg_raise, bg = c.accent_bg_hover, bold = true },
    BlinkCmpLabelMatch = { fg = c.accent, bold = true },
    BlinkCmpGhostText = { fg = c.fg_subtle, italic = true },
    BlinkCmpKindFunction = { fg = c.syn_function },
    BlinkCmpKindMethod = { fg = c.syn_method },
    BlinkCmpKindKeyword = { fg = c.syn_keyword },
    BlinkCmpKindVariable = { fg = c.fg },
    BlinkCmpKindClass = { fg = c.syn_type },
    BlinkCmpKindStruct = { fg = c.syn_type },
    BlinkCmpKindInterface = { fg = c.syn_type },
    BlinkCmpKindSnippet = { fg = c.accent },
    BlinkCmpKindConstant = { fg = c.syn_constant },

    CmpItemAbbrMatch = { fg = c.accent, bold = true },
    CmpItemAbbrMatchFuzzy = { fg = c.accent, bold = true },
    CmpItemAbbrDeprecated = { fg = c.fg_muted, strikethrough = true },
    CmpItemKindFunction = { fg = c.syn_function },
    CmpItemKindMethod = { fg = c.syn_method },
    CmpItemKindKeyword = { fg = c.syn_keyword },
    CmpItemKindVariable = { fg = c.fg },
    CmpItemKindTypeParameter = { fg = c.syn_type },
    CmpItemKindSnippet = { fg = c.accent },

    -- WhichKey
    WhichKey = { fg = c.accent },
    WhichKeyGroup = { fg = c.syn_function },
    WhichKeyDesc = { fg = c.fg },
    WhichKeySeparator = { fg = c.fg_muted },
    WhichKeyBorder = { fg = c.border, bg = bg_float },
    WhichKeyNormal = { bg = bg_float },

    -- Indent Blankline / Snacks
    IblIndent = { fg = c.border_subtle, nocombine = true },
    IblScope = { fg = c.accent_dim, nocombine = true },
    SnacksIndent = { fg = c.border_subtle, nocombine = true },
    SnacksIndentScope = { fg = c.accent_dim, nocombine = true },
    SnacksDashboardHeader = { fg = c.accent },
    SnacksDashboardKey = { fg = c.syn_constant },
    SnacksDashboardDesc = { fg = c.fg_default },
    SnacksDashboardFooter = { fg = c.fg_muted, italic = true },

    -- Trouble
    TroubleNormal = { fg = c.fg, bg = bg_sidebar },
    TroubleText = { fg = c.fg_default },
    TroubleCount = { fg = c.accent, bg = c.accent_bg },

    -- Flash / Leap
    FlashBackdrop = { fg = c.fg_subtle },
    FlashLabel = { fg = c.cursor_fg, bg = c.accent, bold = true },
    FlashMatch = { fg = c.fg_raise, bg = c.bg_search },

    -- Noice / Notify
    NoiceCmdlinePopupBorder = { fg = c.accent },
    NoiceCmdlineIcon = { fg = c.accent },
    NotifyERRORBorder = { fg = c.error },
    NotifyWARNBorder = { fg = c.warning },
    NotifyINFOBorder = { fg = c.info },
    NotifyDEBUGBorder = { fg = c.fg_muted },
    NotifyTRACEBorder = { fg = c.syn_keyword },
    NotifyERRORIcon = { fg = c.error },
    NotifyWARNIcon = { fg = c.warning },
    NotifyINFOIcon = { fg = c.info },
    NotifyERRORTitle = { fg = c.error },
    NotifyWARNTitle = { fg = c.warning },
    NotifyINFOTitle = { fg = c.info },

    -- Mini
    MiniStatuslineModeNormal = { fg = c.cursor_fg, bg = c.accent, bold = true },
    MiniStatuslineModeInsert = { fg = c.cursor_fg, bg = c.syn_method, bold = true },
    MiniStatuslineModeVisual = { fg = c.cursor_fg, bg = c.syn_operator, bold = true },
    MiniStatuslineModeReplace = { fg = c.cursor_fg, bg = c.error, bold = true },
    MiniStatuslineModeCommand = { fg = c.cursor_fg, bg = c.warning, bold = true },
  }

  return hl
end

return M
