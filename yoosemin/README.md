# Korean OCR Tool

## 1. 프로젝트 소개

이 프로젝트는 이미지에 포함된 한국어 문자를 인식하고, 인식된 결과를 텍스트 파일로 저장하는 OCR 프로그램입니다.

EasyOCR 라이브러리를 활용하여 이미지 속 문자를 추출하며, 추출한 내용을 터미널에 출력하고 TXT 파일로 저장할 수 있습니다.

## 2. 주요 기능

- 이미지 파일 경로 입력
- 이미지 속 한국어 문자 인식
- 인식 결과를 터미널에 출력
- 인식된 문장을 TXT 파일로 저장
- 결과 저장 폴더 자동 생성
- 잘못된 이미지 경로 입력 시 오류 안내

## 3. 실행 결과

### 프로그램 실행 화면

![OCR Execution](demo/ocr_execution.png)

### 텍스트 추출 결과

![OCR Result](demo/ocr_result.png)

## 4. 사용 환경 및 라이브러리

- Python 3.10
- EasyOCR 1.7.2
- OpenCV 5.1.0

라이브러리의 상세 버전은 `requirements.txt`에서 확인할 수 있습니다.

## 5. 설치 방법

프로젝트 폴더에서 다음 명령어를 실행합니다.

```bash
pip install -r requirements.txt
```

## 6. 실행 방법

1. 프로젝트 폴더로 이동합니다.
2. 터미널에서 다음 명령어를 입력합니다.

```bash
python main.py
```

3. 이미지 파일 경로를 입력합니다.

예시:

```text
test.png
```

4. OCR 인식 결과가 터미널에 출력됩니다.
5. 인식 결과는 `output` 폴더에 TXT 파일로 저장됩니다.

## 7. 프로젝트 파일 구성

```text
yoosemin/
├── main.py
├── ocr_module.py
├── test.png
├── requirements.txt
├── README.md
├── demo/
│   ├── ocr_execution.png
│   └── ocr_result.png
└── output/
    └── test_result.txt
```

## 8. 참고 자료

- [EasyOCR GitHub](https://github.com/JaidedAI/EasyOCR)
- [EasyOCR Documentation](https://www.jaided.ai/easyocr/)
