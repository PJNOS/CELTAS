# CELTAS — estrutura inicial para Render

Esta é uma base técnica inicial, não a aplicação final nem uma integração Kimura funcional.

## O que inclui
- Serviço FastAPI que serve o protótipo visual existente.
- Endpoint `/health` para verificação do Render.
- `render.yaml` para configuração inicial do serviço.
- Deploy automático desativado (`autoDeploy: false`) para evitar publicações inesperadas.

## Publicação
1. Criar um repositório privado no GitHub.
2. Colocar o conteúdo desta pasta na raiz do repositório.
3. No Render, escolher **New + > Blueprint** e ligar o repositório.
4. Rever o serviço antes de criar. Não adicionar passwords ao repositório.

## Próximas fases obrigatórias
1. Confirmar o método permitido de integração com Kimura Events (API oficial ou outro método autorizado).
2. Criar PostgreSQL persistente e migrações.
3. Implementar autenticação e guardar segredos em Environment Variables/Secret Files do Render.
4. Implementar importação acionada pelo utilizador, com validação, deduplicação e registo de execuções.
5. Ligar os ecrãs a dados reais e testar permissões/backups.

## Segurança
Nunca colocar passwords, cookies de sessão ou tokens no código, GitHub, logs ou pedidos de suporte.
Se uma credencial foi partilhada num chat, alterá-la antes de qualquer integração.
