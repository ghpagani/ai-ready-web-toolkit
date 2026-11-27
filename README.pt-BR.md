# AI Ready Web Toolkit

Skill open source, independente, para desenvolver e auditar sites, landing pages, SaaS e e-commerces preparados para busca, inteligência artificial e agentes. Não é uma certificação nem produto oficial da OpenAI, Anthropic ou Google.

## Uso

1. Baixe `agentic-web-ready-skill.zip` na release e instale no Claude em Personalizar > Skills ou no ChatGPT em Plugins > Skills > Adicionar, quando o recurso estiver disponível no plano/workspace. O ZIP de plugin é uma alternativa nas interfaces compatíveis.
2. Em Codex, copie a pasta `plugins/agentic-web-ready/skills/agentic-web-ready` para `~/.agents/skills/` (todos os projetos) ou `.agents/skills/` no projeto. No Claude Code, use `~/.claude/skills/` ou `.claude/skills/` no projeto. Reinicie a sessão se necessário.
3. Para estabelecer o padrão do projeto, incorpore o texto de `templates/project-instructions.md` ao AGENTS.md e/ou CLAUDE.md já existentes, sem sobrescrever outras regras.
4. Solicite: “Use Agentic Web Ready para auditar e melhorar este projeto. Priorize SEO/GEO e MCP/WebMCP, preserve a arquitetura e implemente somente o que for aplicável. Teste as alterações e registre evidências, pendências e limitações.”

A skill aplica 15 controles com pontuação ponderada e cobertura de evidências; itens não aplicáveis não reduzem a pontuação. Falhas críticas bloqueiam a validação mesmo com uma nota alta. Ela adapta os critérios a sites públicos, negócios locais, SaaS, varejo, marketplaces e aplicações privadas. Não disponibiliza por si só servidor MCP, Wallet ou integração de pagamentos. Os scripts são opcionais e não acessam a rede.

Consulte o [README completo em inglês](README.md) para instruções de marketplace, publicação no GitHub, testes e limitações. A licença é MIT.
