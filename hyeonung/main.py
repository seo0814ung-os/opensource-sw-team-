import argparse
from pathlib import Path
import cv2
from blur_utils import anonymize_faces


def main():
    parser = argparse.ArgumentParser(description="OpenCV 얼굴 자동 블러/모자이크 처리기")
    parser.add_argument("--input", required=True, help="입력 이미지 경로 (예: sample.jpg)")
    parser.add_argument("--output", default="output.jpg", help="저장할 결과 이미지 경로")
    parser.add_argument(
        "--mode",
        choices=["mosaic", "blur"],
        default="mosaic",
        help="처리 방식 선택 (mosaic 또는 blur)",
    )
    parser.add_argument("--blocks", type=int, default=12, help="모자이크 블록 크기 조절")
    parser.add_argument("--blur-ksize", type=int, default=51, help="가우시안 블러 커널 크기(홀수)")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        raise FileNotFoundError(f"입력 파일을 찾을 수 없습니다: {input_path}")

    image = cv2.imread(str(input_path))
    if image is None:
        raise ValueError(f"이미지를 읽을 수 없습니다: {input_path}")

    result, face_count = anonymize_faces(
        image,
        mode=args.mode,
        blur_ksize=args.blur_ksize,
        blocks=args.blocks,
    )

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), result)
    print(f"완료: 총 {face_count}개의 얼굴을 처리하여 '{output_path}'에 저장했습니다.")


if __name__ == "__main__":
    main()
