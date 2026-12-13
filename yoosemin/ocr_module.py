
import easyocr
import os


# 한국어 OCR 리더 생성
reader = easyocr.Reader(['ko'], gpu=False)


def extract_text(image_path):
    """
    이미지에서 한국어 문자를 추출하는 함수
    """

    # 이미지 파일 존재 여부 확인
    if not os.path.isfile(image_path):
        raise FileNotFoundError("이미지 파일을 찾을 수 없습니다.")

    # 이미지에서 문자 인식
    results = reader.readtext(
        image_path,
        detail=0,
        paragraph=True
    )

    # 인식된 문장들을 하나의 문자열로 결합
    extracted_text = "\n".join(results)

    return extracted_text


def save_text(text, output_path):
    """
    추출한 문자를 TXT 파일로 저장하는 함수
    """

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(text)

    print(f"\n텍스트 파일 저장 완료: {output_path}")
