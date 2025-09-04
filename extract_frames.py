#!/usr/bin/env python3
"""
Video Frame Extractor

Este script extrai frames de um vídeo em intervalos regulares (padrão: 5 minutos).
Útil para análise posterior de conteúdo de vídeo.

Uso:
    python extract_frames.py video.mp4
    python extract_frames.py video.mp4 --output frames/ --interval 3

Requisitos:
    pip install opencv-python
"""

import cv2
import os
import argparse
import sys
from pathlib import Path


def format_time(seconds):
    """Converte segundos para formato HH:MM:SS"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    return f"{hours:02d}h{minutes:02d}m{secs:02d}s"


def extract_frames(video_path, output_dir=".", interval_minutes=5):
    """
    Extrai frames de um vídeo a cada intervalo especificado
    
    Args:
        video_path (str): Caminho para o arquivo de vídeo
        output_dir (str): Diretório onde salvar as imagens
        interval_minutes (int): Intervalo em minutos entre frames
    """
    
    # Verifica se o arquivo de vídeo existe
    if not os.path.exists(video_path):
        print(f"Erro: Arquivo '{video_path}' não encontrado.")
        return False
    
    # Cria o diretório de saída se não existir
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    # Abre o vídeo
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print(f"Erro: Não foi possível abrir o vídeo '{video_path}'.")
        return False
    
    # Obtém informações do vídeo
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration_seconds = total_frames / fps
    
    print(f"Informações do vídeo:")
    print(f"  - FPS: {fps:.2f}")
    print(f"  - Total de frames: {total_frames}")
    print(f"  - Duração: {format_time(duration_seconds)}")
    print(f"  - Intervalo: {interval_minutes} minutos")
    print()
    
    # Calcula os intervalos de tempo em segundos
    interval_seconds = interval_minutes * 60
    time_points = []
    current_time = 0
    
    while current_time < duration_seconds:
        time_points.append(current_time)
        current_time += interval_seconds
    
    print(f"Extraindo {len(time_points)} frames...")
    
    # Nome base do arquivo (sem extensão)
    video_name = Path(video_path).stem
    
    # Extrai frames nos pontos de tempo especificados
    extracted_count = 0
    
    for i, time_point in enumerate(time_points):
        # Calcula o número do frame
        frame_number = int(time_point * fps)
        
        # Move para o frame específico
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        
        # Lê o frame
        ret, frame = cap.read()
        
        if ret:
            # Nome do arquivo de saída
            time_str = format_time(time_point)
            filename = f"{video_name}_frame_{time_str}.png"
            output_path = os.path.join(output_dir, filename)
            
            # Salva o frame
            cv2.imwrite(output_path, frame)
            extracted_count += 1
            
            print(f"  [{i+1}/{len(time_points)}] Frame extraído: {filename}")
        else:
            print(f"  Erro ao extrair frame no tempo {format_time(time_point)}")
    
    cap.release()
    
    print(f"\nConcluído! {extracted_count} frames extraídos em '{output_dir}'")
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Extrai frames de um vídeo em intervalos regulares",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos:
  python extract_frames.py video.mp4
  python extract_frames.py video.mp4 --output frames/
  python extract_frames.py video.mp4 --interval 3 --output analysis/
        """
    )
    
    parser.add_argument(
        "video_path",
        help="Caminho para o arquivo de vídeo"
    )
    
    parser.add_argument(
        "--output", "-o",
        default=".",
        help="Diretório onde salvar as imagens (padrão: diretório atual)"
    )
    
    parser.add_argument(
        "--interval", "-i",
        type=int,
        default=5,
        help="Intervalo em minutos entre frames (padrão: 5)"
    )
    
    args = parser.parse_args()
    
    # Valida argumentos
    if args.interval <= 0:
        print("Erro: Intervalo deve ser maior que 0.")
        sys.exit(1)
    
    print(f"Video Frame Extractor")
    print(f"=====================")
    print(f"Vídeo: {args.video_path}")
    print(f"Saída: {args.output}")
    print(f"Intervalo: {args.interval} minutos")
    print()
    
    # Extrai os frames
    success = extract_frames(args.video_path, args.output, args.interval)
    
    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()