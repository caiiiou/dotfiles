return {
  {
    "mason-org/mason-lspconfig.nvim",
    dependencies = {
      {
        "mason-org/mason.nvim",
        opts = {},
        config = function(_, opts)
          require("mason").setup(opts)
          -- Non-LSP tools (formatters/linters)
          local tools = { "shfmt", "shellcheck", "prettier" }
          local registry = require("mason-registry")
          registry.refresh(function()
            for _, name in ipairs(tools) do
              local pkg = registry.get_package(name)
              if not pkg:is_installed() then
                pkg:install()
              end
            end
          end)
        end,
      },
      "neovim/nvim-lspconfig",
    },
    opts = {
      ensure_installed = {
        "clangd",
        "lua_ls",
        "rust_analyzer",
        "pyright",
        "ruff",
        "bashls",
        "marksman",
      },
    },
  },

  -- Teach lua_ls about the Neovim API
  {
    "folke/lazydev.nvim",
    ft = "lua",
    opts = {
      library = { { path = "${3rd}/luv/library", words = { "vim%.uv" } } },
    },
  },

  {
    "saghen/blink.cmp",
    version = "1.*",
    dependencies = { "rafamadriz/friendly-snippets" },
    opts = {
      keymap = { preset = "default" },
      completion = { documentation = { auto_show = true } },
      signature = { enabled = true },
      sources = {
        default = { "lazydev", "lsp", "path", "snippets", "buffer" },
        providers = {
          lazydev = { name = "LazyDev", module = "lazydev.integrations.blink", score_offset = 100 },
        },
      },
    },
  },
}
