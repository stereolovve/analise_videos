# Video Frame Extractor

Script Python para extrair frames de vídeos em intervalos regulares (padrão: 5 minutos) para análise posterior.

## Instalação

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Uso

### Uso básico (extrai frames a cada 5 minutos):
```bash
python extract_frames.py video.mp4
```

### Especificar pasta de saída:
```bash
python extract_frames.py video.mp4 --output frames/
```

### Alterar intervalo (exemplo: 3 minutos):
```bash
python extract_frames.py video.mp4 --interval 3
```

### Exemplo completo:
```bash
python extract_frames.py meu_video.mp4 --output analise/ --interval 2
```

## Opções disponíveis

- `video_path`: Caminho para o arquivo de vídeo (obrigatório)
- `--output, -o`: Diretório onde salvar as imagens (padrão: diretório atual)
- `--interval, -i`: Intervalo em minutos entre frames (padrão: 5)

## Formato dos arquivos gerados

Os frames extraídos são salvos como arquivos PNG com o formato:
```
{nome_do_video}_frame_{HH}h{MM}m{SS}s.png
```

Exemplo: `meu_video_frame_00h05m00s.png`, `meu_video_frame_00h10m00s.png`

## Formatos de vídeo suportados

O script suporta todos os formatos de vídeo compatíveis com OpenCV, incluindo:
- MP4
- AVI
- MOV
- MKV
- FLV
- WMV

## Exemplo de saída

```
Video Frame Extractor
=====================
Vídeo: exemplo.mp4
Saída: frames/
Intervalo: 5 minutos

Informações do vídeo:
  - FPS: 30.00
  - Total de frames: 54000
  - Duração: 00h30m00s
  - Intervalo: 5 minutos

Extraindo 6 frames...
  [1/6] Frame extraído: exemplo_frame_00h00m00s.png
  [2/6] Frame extraído: exemplo_frame_00h05m00s.png
  [3/6] Frame extraído: exemplo_frame_00h10m00s.png
  [4/6] Frame extraído: exemplo_frame_00h15m00s.png
  [5/6] Frame extraído: exemplo_frame_00h20m00s.png
  [6/6] Frame extraído: exemplo_frame_00h25m00s.png

Concluído! 6 frames extraídos em 'frames/'
```