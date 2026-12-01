# Kit de produção – Instagram @machadoseguross

Modelos usados pelo Claude para criar as peças da Machado Corretora de Seguros.

- `logo_full.png` – logo oficial (fundo transparente). Obrigatória em TODA peça (Reels canto superior esquerdo 210px em (44,60); carrossel no rodapé 215px; story 340px).
- `base.py` – carrosséis 1080x1350 e stories 1080x1920 (fundo azul-marinho, amarelo, Inter Display). `story(...)` gera story.
- `avisa.py` – exemplo de carrossel de 7 slides (capa com caixa branca de título, slides numerados, slide final com "SALVA E MANDA PRA QUEM PRECISA" + WhatsApp).
- `base_parts.py`, `head.py`, `cta.py`, `reel5v2.py` – motor dos Reels 1080x1920 30fps com narração (ElevenLabs), legenda palavra a palavra e efeitos. `segs.json` = falas com tempos (silencedetect). Rodar: `python3 reel5v2.py stills 1 5 10` para prévias e `python3 reel5v2.py render`.

Padrão viral (análise @danibarbizan, dez/2026): título fixo em caixa branca no topo; gancho visual já no 1º quadro; 20–30 s; cenas de ~3 s; cena "MANDA PRA QUEM PRECISA SABER"; nome Machado falado no final e logo sempre visível.
