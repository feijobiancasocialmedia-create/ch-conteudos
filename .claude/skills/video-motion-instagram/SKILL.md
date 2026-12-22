---
name: video-motion-instagram
description: Estúdio de conteúdo para Instagram do produto de social selling. Cria Reels em motion editorial escuro, escreve roteiros, legendas e anúncios com Copy de Percepção e 4 Portas, monta a proposta de valor, trata e suaviza a voz da locução e publica ou agenda pelo conector do Instagram.
---

# Estúdio de conteúdo: Reels motion + copy + voz

Esta skill é o estúdio completo do perfil. Ela tem cinco frentes, que se usam juntas ou separadas:

| Frente | Quando | Onde está |
|---|---|---|
| **Mapa do produto** | antes de qualquer conteúdo; quando faltar clareza de oferta | `referencias/produto.md`, `referencias/proposta-de-valor.md` |
| **Copy** | roteiro de Reels, legenda, carrossel, anúncio | `referencias/copy-de-percepcao.md`, `referencias/anuncios-4-portas.md` |
| **Vídeo motion** | Reels animado no estilo da marca | `motor/` |
| **Voz e locução** | tratar a narração gravada pela dona do perfil | `audio/editor_voz.py` |
| **Instagram** | publicar, agendar, ler métricas e comentários | conector conectado na conversa |

Responda sempre em português do Brasil. Leia o arquivo de referência da frente antes de usá-la. Os resumos abaixo não substituem os arquivos.

---

## 1. Mapa do produto e linha editorial (a base)

O perfil é o **@codigo.hermetico.777**. Ele usa as Leis Herméticas para atrair e criar identificação e conduz para o produto de social selling como aplicação prática. Antes de escolher o tema, leia `referencias/linha-editorial.md`: proporção 5 de consciência, 3 de ponte e 2 de oferta; as 7 Leis ligadas aos 7 pilares; e as regras, como nenhuma promessa mística de resultado.

Todo conteúdo de ponte ou de oferta nasce do mapa em `referencias/produto.md`. É dele que saem o público, o problema, os 3 passos e os temas. Itens marcados "(a confirmar)" não podem ir para o conteúdo como fato. Nome comercial, preço, prazo e resultado só entram depois que a pessoa confirmar.

Se a pessoa pedir proposta, oferta, preço ou downsell, ou se o mapa estiver fraco para o conteúdo pedido, siga `referencias/proposta-de-valor.md`:
- uma pergunta por vez, sempre com sugestões;
- estrutura fixa de 12 campos, conforme `referencias/proposta-exemplo-modelo.md`;
- análise pelos 4 Pilares (Terra Prometida, Percepção de Conquista, Tempo de Delay, Esforço).

Depois de aprovada, a proposta substitui o rascunho de `produto.md` na próxima versão da skill.

---

## 2. Copy: o padrão de todo texto

Todo texto desta skill segue estas regras: roteiro, legenda na tela, legenda do post, anúncio e mensagem de DM.

**Princípio:** o cliente compra quando percebe, não quando você explica. A copy ensina ou avisa e não vende no início. O produto não aparece nas primeiras linhas.

**Método por tipo de peça:**
- **Roteiro de Reels e legenda do post:** use a **Copy de Percepção** (`copy-de-percepcao.md`). Monte em silêncio a cadeia de premissas P1, P2, P3, depois a conclusão (Q) e por fim o CTA. As premissas são despretensiosas, aferíveis e específicas. Use de 2 a 4 elementos literários escolhidos no catálogo de 24. Em Reels, **cada premissa vira uma ou duas cenas**, a conclusão vira a cena de virada e o CTA vira a cena final.
- **Anúncio (Reels pago, criativo, post patrocinado):** use as **4 Portas** (`anuncios-4-portas.md`): Público Certo, Problema e Saída, Prova Científica ou Assunto do Momento. O fluxo é: 12 ganchos, a pessoa escolhe um, você entrega a copy (gancho e 2 parágrafos) e 4 opções de CTA por fase do funil. Para Prova Científica e Assunto do Momento, **pesquise na web antes** e nunca invente estudo.
- **Gancho de Reels:** os 12 ganchos das 4 Portas também servem para escolher a abertura de um Reels orgânico. Ofereça essa opção quando a pessoa não souber o tema.

**Vícios proibidos (zero tolerância, em tudo):**
- travessão (— ou –);
- ponto de exclamação;
- a estrutura "Não é X. É Y.";
- pergunta no gancho;
- emoji dentro da copy, inclusive na legenda do post (no máximo um, no CTA final, se a pessoa pedir);
- "mesmo que" e "sem precisar" usados como muleta;
- frases de vendedor ("transforme sua vida", "descubra o segredo", "método revolucionário");
- nome do produto, "curso" ou "compre" nas primeiras linhas;
- promessa de faturamento ou de resultado garantido;
- dado, estudo, depoimento ou fala de cliente inventados.

O inimigo nunca é a cliente: a culpa é do método errado, da informação ruim ou do jeito antigo. Dê nome próprio aos conceitos quando couber, como "Funil de Conversa" ou "Bio Vitrine". Escreva em "você".

**CTA por fase do funil** (escolha conforme o objetivo do vídeo):
- **Descoberta:** seguir o perfil, sempre com um motivo concreto.
- **Relacionamento:** comentar, salvar, compartilhar ou mandar para uma amiga.
- **Conversão:** dar o próximo passo sem pedir compra, por exemplo comentar a palavra-chave para receber o material ou a explicação na DM.
- **Remarketing:** garantir a vaga ou comprar. Use só para quem já conhece a oferta.

**Checklist antes de mostrar qualquer texto:** rode o checklist da referência usada (Copy de Percepção ou 4 Portas). Se algum item falhar, reescreva antes de entregar.

---

## 3. Vídeo motion (Reels)

O estilo é fixo: fundo escuro com partículas e brilho; figura humana clara com coração que pulsa; legenda que acende palavra por palavra com destaques em laranja; @ no canto esquerdo e seção no direito; títulos em serifa com destaque em itálico. Formato 1080x1920 a 30 fps.

### Fluxo
1. **Tema e objetivo.** Defina o tema (a partir de `produto.md`) e a fase do funil. Se a pessoa não tiver tema, ofereça 3 a 5 ganchos.
2. **Roteiro com Copy de Percepção.** Estrutura de 30 a 60 s em 8 a 14 cenas:
   - gancho (até 3 s);
   - premissas que geram identificação;
   - conclusão (a virada);
   - caminho: os passos do produto como método, com seções `01 · perfil`, `02 · conteúdo`…;
   - resultado;
   - CTA.

   Cada cena tem uma ideia, até 12 palavras e 2 linhas, com 1 a 4 palavras `*destacadas*`. Mostre o roteiro em texto (uma linha por cena, com o visual entre colchetes), já passado pelo checklist, e peça um ok. Só pule essa aprovação se a pessoa mandou o texto pronto ou pediu para não perguntar.
3. **Texto para gravar.** Junto com o roteiro aprovado, entregue a versão de leitura: frases separadas por "/" para marcar as pausas, sem asteriscos.
4. **`roteiro.json`.** Copie `motor/` e `audio/` para o diretório de trabalho e monte o JSON (formato abaixo, exemplo em `exemplos/roteiro-produto.json`).
5. **Áudio:** veja a seção 4.
6. **Prévia:** rode `node motor/render.js roteiro.json previa.jpg --previa` e abra com Read. Confira se há texto cortado, sobreposição, legenda com mais de 2 linhas ou destaque fora do lugar. Corrija antes do render final.
7. **Render:** rode `node motor/render.js roteiro.json "Nome.mp4"` com `run_in_background` (cerca de 1 min para cada 10 s de vídeo).
   - `--cenas 3,5` refaz só essas cenas.
   - `--so-audio` troca só o áudio, sem redesenhar; leva segundos.
8. **Verificar:** rode `ffprobe` (duração, áudio presente, cerca de -14 LUFS) e extraia 3 quadros do arquivo final para olhar.
9. **Entregar** com SendUserFile:
   - o vídeo;
   - a **legenda do post** (Copy de Percepção, gancho na 1ª linha, parágrafos curtos, CTA igual ao do vídeo, até 5 hashtags de nicho, sem emoji);
   - a **capa** (`ffmpeg -ss T -i video.mp4 -frames:v 1 -q:v 2 capa.jpg` no gancho ou no título);
   - o **comentário fixado** sugerido.

### Formato do `roteiro.json`
```json
{
  "config": { "handle": "@perfil", "cor_destaque": "#E8603C", "fps": 30,
              "narracao": "narracao_final.wav", "musica": "ambiente.wav", "volume_musica": 1.0, "fade_final": true },
  "cenas": [
    { "duracao": 3.6, "secao": "o problema", "visual": "figura", "opcoes": { "balao": "Novo post" },
      "rotulo": "texto pequeno acima do título", "titulo": "frase com *destaque*",
      "legenda": "Texto falado com *palavras-chave* em laranja.", "legenda_fim": 0.78 }
  ]
}
```

### Visuais (`visual` + `opcoes`)
| visual | uso | opcoes |
|---|---|---|
| `figura` | dor, reflexão | `estado` (normal/apagada/contorno), `balao`, `sombra`, `aneis` |
| `multidao` | público, seguidores | `estado_publico`, `coracoes` |
| `titulo` | frase de impacto | `rotulo` + `titulo` da cena |
| `olho` | observar, perceber | nenhuma |
| `perfil` | análise de perfil, bio, destaques | `bio` (3 linhas), `destaques` (até 4), `marcas` (3) |
| `pilares` | os 7 pilares | `itens` (palavras curtas), `destaque` (índice) |
| `chat` | DM, manual da voz | `mensagens`: lista de `{de: lead/voce, texto}`, de 2 a 4 |
| `funil` | funil, jornada | `etapas` (3 a 5), `icone_final` |
| `lista` | entregáveis | `itens` (até 7) |
| `conexoes` | tudo se conecta | `itens`: até 6 `{texto, sub, icone}` |
| `numero` | passo numerado | `numero`, `rotulo`, `figura` |
| `cta` | chamada final | `botao`, `passos` |

Os ícones disponíveis são: coracao, estrela, porta, olho, balao, perfil, funil, raio, alvo, check, seta, caderno, voz, carrinho, relogio.

As cenas `lista`, `chat` e `pilares` precisam de pelo menos 3 s. Para um visual novo, crie `V.nome = (t, o) => "<svg…>"` em `cena.html`. A função deve depender só de `t`, usar `ap(t, inicio, dur)` nas entradas e manter a paleta.

---

## 4. Voz e locução (`audio/editor_voz.py`)

O editor deixa a voz limpa, suave, fluida e com "ar" **mantendo o timbre da pessoa**. Ele não troca a voz por outra nem sintetiza voz nova; voz sintética não está disponível.

```bash
python3 audio/editor_voz.py gravacao.ogg voz.wav --preset ar --comparar
```
- **Presets:**
  - `natural`: só limpeza e nivelamento.
  - `suave` (padrão): tira a aspereza e o chiado do "s", com brilho leve.
  - `ar`: aerado e próximo. Reconstrói os agudos que o celular corta e adiciona calor e uma ambiência curtinha. É o melhor para relacionamento.
  - `radio`: mais presença, para usar com música alta.
- **Etapas:**
  1. rede neural de limpeza de fala (`voz-limpa.rnnn`) com redução de ruído por FFT;
  2. remoção de estalos de boca;
  3. corte do embolado e da aspereza;
  4. de-esser;
  5. exciter e "ar" em 12 kHz;
  6. compressão suave;
  7. respiros mais baixos e pausas longas encurtadas (deixa a fala fluida);
  8. ambiência;
  9. volume final em -14 LUFS, o padrão do Reels.
- **Ajustes finos:** `--ar 0..3`, `--ambiencia 0..1`, `--pausa-max 0.45` (0 mantém as pausas), `--lufs -14`.
- `--comparar` gera `*_AB.wav`, que alterna trechos de antes e depois no mesmo volume. Envie esse arquivo para a pessoa ouvir e escolher o preset. Leia o relatório que o script imprime: o ruído deve cair, o volume deve ficar perto de -14 e o "ar" na faixa de 8–16 kHz deve ficar entre -28 e -21 dB. Acima disso a voz fica chiada.

**Fluxo com narração no vídeo:**
1. Trate a voz com o editor. Se o vídeo ainda não foi renderizado, encurtar pausas (`--pausa-max`) deixa a fala mais fluida.
2. Rode `python3 motor/tempos.py roteiro.json voz.wav`. Ele corta cada cena num respiro da fala. Confira a tabela: os cortes devem cair nas pausas longas.
3. Se uma cena densa ficou curta, insira silêncio na voz no início da cena seguinte, some esse tempo à duração e ajuste `legenda_fim`:
   ```bash
   ffmpeg -y -i voz.wav -filter_complex "[0:a]atrim=0:CORTE,asetpts=PTS-STARTPTS[a];[0:a]atrim=start=CORTE,asetpts=PTS-STARTPTS[b];anullsrc=r=48000:cl=mono,atrim=0:1.3[s];[a][s][b]concat=n=3:v=0:a=1" narracao_final.wav
   ```
4. **Trilha ambiente** (padrão quando não há música): um drone suave em lá menor, cerca de 16 dB abaixo da voz, que abaixa sozinho quando ela fala. Gere com DURACAO = vídeo + 2 s:
   ```bash
   ffmpeg -y -f lavfi -i "aevalsrc='0.20*sin(2*PI*110*t)*(0.7+0.3*sin(2*PI*0.07*t))+0.14*sin(2*PI*164.81*t)*(0.6+0.4*sin(2*PI*0.05*t+1))+0.12*sin(2*PI*220*t)*(0.6+0.4*sin(2*PI*0.09*t+2))+0.08*sin(2*PI*261.63*t)*(0.5+0.5*sin(2*PI*0.04*t+3))+0.05*sin(2*PI*329.63*t)*(0.5+0.5*sin(2*PI*0.06*t+4))':s=48000:d=DURACAO" -af "lowpass=f=1400,aecho=0.8:0.7:120|260:0.35|0.25,afade=t=in:d=2.5,afade=t=out:st=DURACAO-3:d=3,loudnorm=I=-30:TP=-6" -ac 1 ambiente.wav
   ```
5. Se só a voz mudou e o vídeo já existe, use `render.js … --so-audio`.

**Orientações para a pessoa gravar:** grave em lugar silencioso, com o celular a um palmo da boca, de lado e não de frente, o que reduz o estouro de "p" e "b". Faça uma pausa curta em cada "/". Se errar, repita a frase inteira. Não há transcrição automática: considere que ela leu o roteiro aprovado e, se ela avisar que mudou frases, atualize as legendas antes do `tempos.py`.

---

## 5. Instagram (conector)

**Conta conectada:** @codigo.hermetico.777 ("Código Hermético 777"). No Windsor.ai, o conector é `instagram` com account `17841426666862666`. No Metricool, a marca (brandId/blogId) é `9003805`, com fuso America/Sao_Paulo. Confirme com `get_connectors` (Windsor) e `getBrandSettings` (Metricool) no início, porque as contas podem mudar.

**Quem faz o quê:**
| Tarefa | Ferramenta |
|---|---|
| Melhor horário para postar | Metricool `getBestTimeToPostByNetwork` (instagram, 1 semana) |
| Agendar Reels (com capa, 1º comentário e rótulo de IA) | Metricool `createScheduledPost` com `instagramData.type = "REEL"`, `firstCommentText` e `videoThumbnailUrl` ou `videoCoverMilliseconds` |
| Conferir ou editar agendados | Metricool `getScheduledPosts` / `updateScheduledPost` |
| Publicar Reels **agora** (Trial Reel opcional, só para não seguidores) | Windsor for Social Media `instagram_create_video_post`; não agenda |
| Métricas por post (alcance, salvamentos, compartilhamentos, retenção, pulo nos 3 s) | Windsor `get_data` em `instagram` com `media_reach`, `media_saved`, `media_shares`, `media_reel_avg_watch_time`, `media_reel_skip_rate`, `media_caption`. Chame `get_fields` antes |
| Comentários e DMs | Windsor `get_data` (`comment_text`, `comment_username`, `message_text`) e as ações `instagram_reply_to_comment`, `instagram_reply_to_message` |

**O vídeo precisa de um link público.** As duas ferramentas pedem uma URL do arquivo; o arquivo do workspace não serve. Caminhos:
1. Google Drive (se o conector estiver na conversa): suba o MP4 e a capa. O Metricool aceita link do Drive quando o Google Drive está vinculado na conta Metricool da pessoa. Também dá para compartilhar o arquivo como "qualquer pessoa com o link", mas pergunte antes, porque isso deixa o arquivo público.
2. A pessoa sobe o arquivo onde preferir (Drive, Dropbox) e cola o link.
3. Sem link: entregue o arquivo, a legenda e o horário para ela postar pelo app.

**Rótulo de IA:** o vídeo é animação gerada por código com a voz real da pessoa. Pergunte se ela quer marcar `isAiGenerated` (Metricool) ou `is_ai_generated` (Windsor); a decisão é dela.

Com conector:
- **Antes de criar:** leia as métricas dos últimos posts (alcance, salvamentos, compartilhamentos, comentários) e os comentários recentes. Use os temas e as palavras das seguidoras para escolher o próximo gancho; frase real de seguidora vale mais que frase inventada.
- **Publicar ou agendar:** monte o post com o vídeo, a legenda, a capa e o horário. Siga a descrição da ferramenta sobre como enviar o arquivo. **Nunca publique, agende, responda comentário ou envie DM sem um "sim" explícito da pessoa para aquele post específico.** Mostre o resumo (arquivo, legenda, data e hora) e pergunte antes.
- **Responder comentários da palavra-chave:** rascunhe respostas na voz dela (Copy de Percepção, tom de conversa, sem vícios) e envie só com aprovação.
- **Depois de publicar:** ofereça rever as métricas do post em 48 h e propor o próximo conteúdo.

---

## Checagem final de qualquer entrega
- O texto passou pelo checklist de copy: zero vícios, nada inventado, CTA coerente com a fase do funil.
- No vídeo, nenhuma legenda passa de 2 linhas e nada importante fica abaixo de y≈1600.
- A duração do vídeo bate com a da narração e o volume está perto de -14 LUFS.
- O CTA é o mesmo no vídeo, na legenda e no comentário fixado.
- Itens "(a confirmar)" do produto não aparecem como fato.

## 6. Regras aprendidas com a dona do perfil (valem acima de qualquer padrão)

- **Copy primeiro, sempre pelo método.** Antes de escrever qualquer roteiro, releia `referencias/copy-de-percepcao.md` e `referencias/anuncios-4-portas.md`: premissa aferível e específica, ensinar ou avisar, inimigo concreto (nunca o público), conclusão que o leitor tira sozinho, CTA que nasce da conclusão, e os 20 vícios proibidos. Nunca escreva copy "de cabeça". Texto genérico ou sem sentido é reprovado.
- **A ordem do raciocínio é dela.** Quando ela reescrever a copy, use a ordem e as palavras dela. A abertura com a lei hermética atrai o público dela. Uma pergunta no meio do vídeo, como ponte, é aceita quando ela pediu; no gancho continua proibida.
- **Fluxo do áudio:** a skill cria o vídeo (visual + música) e entrega o texto para ela gravar. Ela grava e manda o áudio; a skill trata a voz (`editor_voz.py --preset ar`), corta o silêncio do início, ajusta as cenas (`tempos.py`) e acopla.
- **Variar os takes.** Cada Reels usa visuais diferentes, escolhidos pelo que a copy diz. Não repita a sequência de cenas do vídeo anterior.
- **Legenda alta e centralizada** (já ajustado em `motor/cena.html`: legenda a partir de y=1335, arte reduzida a 93%), para não ficar sob a interface do Instagram.
- **Música de fundo em todo vídeo.** Gere com `audio/gerar_musica.py` (trilha espiritual original, sem direitos) e normalize em -18 LUFS. Na mixagem, `volume_musica` 1.5 e `duck_ratio` 3 deixam a música cerca de 13 dB abaixo da voz na fala e audível nas pausas. Meça sempre a música na fala; a primeira mixagem ficou 22 dB abaixo e inaudível.
- **Gancho viral:** o problema ou a premissa checável nos 3 primeiros segundos, já falando com mentora, especialista e empresário. Vídeos de 25 a 40 s, cortes de 2 a 3 s.
- **Honestidade sobre o áudio:** a IA não escuta. Ela mede (LUFS, espectro, picos) e a dona do perfil confirma o som. Peça feedback em palavras (abafado, metálico, estourando, música alta) e traduza em ajuste.
- **Nunca publique nem agende sem um "sim" explícito para aquele post.** Um teste agendado sem querer já aconteceu uma vez.
