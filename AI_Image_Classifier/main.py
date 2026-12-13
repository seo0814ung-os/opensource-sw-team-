"""Command-line entry point for AI Image Classifier."""
import argparse
import sys
from pathlib import Path

from src.classifier import ImageTextClassifier, parse_labels, save_results


def build_parser():
    parser = argparse.ArgumentParser(
        description="CLIP 모델로 이미지와 후보 문장의 유사도를 비교합니다."
    )
    parser.add_argument("--image", required=True, help="분석할 이미지 파일 경로")
    parser.add_argument(
        "--labels", required=True,
        help='비교할 후보 항목을 쉼표로 구분해 입력 (예: "고양이, 강아지, 자동차")'
    )
    parser.add_argument("--output", help="결과를 저장할 CSV 파일 경로")
    parser.add_argument(
        "--model", default="openai/clip-vit-base-patch32",
        help="Hugging Face 모델 ID (기본값: openai/clip-vit-base-patch32)"
    )
    return parser


def main():
    args = build_parser().parse_args()
    image_path = Path(args.image)
    labels = parse_labels(args.labels)

    if not image_path.is_file():
        print(f"오류: 이미지 파일을 찾을 수 없습니다: {image_path}", file=sys.stderr)
        return 2
    if not labels:
        print("오류: 비교할 후보 항목을 1개 이상 입력해야 합니다.", file=sys.stderr)
        return 2

    try:
        print("모델을 불러오고 이미지를 분석합니다. 최초 실행 시 모델 다운로드가 필요합니다.")
        classifier = ImageTextClassifier(model_id=args.model)
        results = classifier.classify(image_path, labels)
    except Exception as exc:
        print(f"분석 중 오류가 발생했습니다: {exc}", file=sys.stderr)
        print("인터넷 연결, 패키지 설치, 이미지 파일 형식을 확인하세요.", file=sys.stderr)
        return 1

    print("\n분석 결과")
    print("-" * 42)
    for rank, (label, score) in enumerate(results, start=1):
        print(f"{rank:>2}. {label:<24} {score:.4f}")
    print("-" * 42)

    if args.output:
        try:
            save_results(results, args.output)
            print(f"결과 저장 완료: {args.output}")
        except OSError as exc:
            print(f"CSV 저장 실패: {exc}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
