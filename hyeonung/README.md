# Auto Face Anonymizer (OpenCV)

## 1. 프로젝트 개요
OpenCV의 Haar Cascade 얼굴 검출기를 활용해 이미지 속 얼굴 영역을 자동으로 찾고,
모자이크(`mosaic`) 또는 가우시안 블러(`blur`)로 비식별화 처리해 저장하는 오픈소스 도구입니다.

## 2. 데모 및 실행 예시
* 처리 전후 비교 이미지:
![Demo](demo/result.png)
*(실행 결과 이미지를 `demo/result.png`로 업로드하면 이곳에 자동으로 표시됩니다.)*

## 3. 사용한 패키지 및 버전
* Python 3.9+
* `opencv-python>=4.8.0`

설치 명령어:
```bash
pip install -r requirements.txt
