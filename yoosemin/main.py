
import os
from ocr_module import extract_text, save_text


def main():
    print("=" * 40)
    print("       Korean OCR Tool")
    print("=" * 40)

    # 이미지 경로 입력
    image_path = input("\n이미지 파일 경로를 입력하세요: ").strip()
    image_path = image_path.strip('"')

    try:
        # OCR 실행
        print("\n이미지에서 한국어 문자를 인식하고 있습니다...")
        result = extract_text(image_path)

        # 인식 결과 출력
        print("\n========== OCR 결과 ==========")

        if not result.strip():
            print("인식된 문자가 없습니다.")
            return

        print(result)
        print("==============================")

        # 결과 저장 폴더 생성
        output_dir = "output"
        os.makedirs(output_dir, exist_ok=True)

        # TXT 파일 이름 설정
        filename = os.path.splitext(
            os.path.basename(image_path)
        )[0]

        output_path = os.path.join(
            output_dir,
            filename + "_result.txt"
        )

        # TXT 파일 저장
        save_text(result, output_path)

    except FileNotFoundError as e:
        print(f"\n오류: {e}")

    except Exception as e:
        print(f"\n프로그램 실행 중 오류 발생: {e}")


if __name__ == "__main__":
    main()
