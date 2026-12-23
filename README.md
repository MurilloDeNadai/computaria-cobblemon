# Computaria Cobblemon

Modpack de Cobblemon 1.8.4 para Minecraft 1.21.1 (NeoForge 21.1.268).

## Como instalar

Baixe o pacote na [última release](https://github.com/MurilloDeNadai/computaria-cobblemon/releases/latest) e importe em um **perfil novo**. Depois, coloque os arquivos à parte nas pastas indicadas abaixo. **Sem os mods, você não entra no servidor.**

### Modrinth App (arquivo `.mrpack`)

Baixe à parte estes 5 mods:

| Mod | Arquivo |
|---|---|
| FTB Quests | [ftb-quests-neoforge-2101.1.42.jar](https://maven.ftb.dev/releases/dev/ftb/mods/ftb-quests-neoforge/2101.1.42/ftb-quests-neoforge-2101.1.42.jar) |
| FTB Library | [ftb-library-neoforge-2101.1.41.jar](https://maven.ftb.dev/releases/dev/ftb/mods/ftb-library-neoforge/2101.1.41/ftb-library-neoforge-2101.1.41.jar) |
| FTB Teams | [ftb-teams-neoforge-2101.1.12.jar](https://maven.ftb.dev/releases/dev/ftb/mods/ftb-teams-neoforge/2101.1.12/ftb-teams-neoforge-2101.1.12.jar) |
| CobbleDex Mastery | [CDM-1.0.0-NeoForge.jar](https://www.curseforge.com/minecraft/mc-mods/cobbledex-mastery/files/10027411) |
| Raid Den Plus | [RaidDenPlus-0.2.0-NeoForge.jar](https://www.curseforge.com/minecraft/mc-mods/cobblemon-raid-den-plus/files/10460545) |

### CurseForge (arquivo `-curseforge.zip`)

Baixe à parte este mod e coloque na pasta `mods`:

| Mod | Arquivo |
|---|---|
| Cobblemon Pokemon Badges | [cobblemonpokemonbadges-neoforge-0.1.1.jar](https://cdn.modrinth.com/data/pPldOOeY/versions/xCPOrDQJ/cobblemonpokemonbadges-neoforge-0.1.1.jar) |

Baixe também estes três pacotes de recursos e coloque na pasta `resourcepacks`, **sem mudar o nome do arquivo**. Eles são opcionais: sem eles o jogo funciona, só perde as animações, os papéis de parede e as músicas de batalha.

| Pacote | Arquivo |
|---|---|
| CobbleMotion | [Cobblemotion v1.6.zip](https://cdn.modrinth.com/data/lIDAJAby/versions/R7qJrnqr/Cobblemotion%20v1.6.zip) |
| Wallpapers Plus | [Wallpapers Plus! 2.0.zip](https://cdn.modrinth.com/data/fR0AN6tJ/versions/WpwHLls7/Wallpapers%20Plus%21%202.0.zip) |
| Resonant Battles | [Resonant Battles v1.1.zip](https://cdn.modrinth.com/data/jrT7BXsi/versions/6qn33JTo/Resonant%20Battles%20v1.1.zip) |

A licença desses arquivos não permite que eles venham dentro do pacote.

## Lançar uma versão nova

1. Atualize `pack/` (inclusive o `versionId` em `pack/modrinth.index.json`) e `curseforge.json`.
2. Escreva as novidades em `notas/<versão>.md`, com a lista de mods à parte. Mudar uma nota depois atualiza a release.
3. Envie a tag `v<versão>`. O GitHub monta os dois arquivos e publica a release.

## Créditos

Baseado no modpack oficial do Cobblemon para NeoForge (MPL-2.0). Cada mod pertence ao seu autor e segue a própria licença; a lista completa está em [curseforge.json](curseforge.json).
