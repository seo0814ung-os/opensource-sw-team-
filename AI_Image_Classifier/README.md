# AI Image Classifier

CLIP 모델을 이용해 이미지와 사용자가 입력한 후보 문장 사이의 의미적 유사도를 계산하는 오픈소스 이미지 분석 프로그램입니다.

## 1. 프로젝트 개요

이 프로그램은 Hugging Face Transformers의 CLIP 모델을 사용합니다. 사용자가 이미지 파일과 비교할 후보 항목을 입력하면, 이미지와 각 후보 문장의 유사도를 계산해 높은 순서대로 출력합니다.

예를 들어 고양이 사진과 `고양이, 강아지, 자동차`라는 후보를 입력하면 각 후보의 유사도 점수를 비교할 수 있습니다. 이 점수는 모델의 상대적인 예측 결과이며, 실제 확률이나 정답을 보장하지 않습니다.

### 주요 기능
- 이미지 파일 입력 및 유효성 검사
- 사용자가 지정한 후보 문장과 이미지의 유사도 비교
- 유사도 순위 및 점수 출력
- 결과를 CSV 파일로 저장
- CPU 또는 CUDA 환경에서 실행

## 2. 사용 기술 및 패키지

- Python 3.10 이상
- `transformers==4.46.3`
- `torch>=2.2.0`
- `Pillow>=10.0.0`

AI 모델: `openai/clip-vit-base-patch32` (Hugging Face Hub에서 최초 실행 시 다운로드)

## 3. 설치 방법

프로젝트 폴더에서 가상환경을 만든 뒤 패키지를 설치합니다.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS / Linux:
```bash
source .venv/bin/activate
```

패키지 설치:
```bash
pip install -r requirements.txt
```

PyTorch 설치가 운영체제나 CUDA 버전에 따라 달라질 수 있습니다. GPU 사용이 필요하면 PyTorch 공식 설치 안내에서 환경에 맞는 명령어를 확인하세요.

## 4. 실행 방법

```bash
python main.py --image examples/sample.jpg --labels "고양이, 강아지, 자동차, 풍경"
```

CSV 파일로 저장하려면:
```bash
python main.py --image examples/sample.jpg --labels "고양이, 강아지, 자동차" --output results.csv
```

이미지 경로와 후보 항목은 실행할 때 직접 지정할 수 있습니다.

## 5. 실행 예시

```text
이미지: examples/sample.jpg
분석 중... (최초 실행 시 모델 다운로드에 시간이 걸릴 수 있습니다.)

분석 결과
----------------------------------------
 1. 고양이                  0.8421
 2. 강아지                  0.1035
 3. 자동차                  0.0328
----------------------------------------
```

위 점수는 출력 형식을 설명하기 위한 예시이며 실제 분석 결과가 아닙니다. 실제 점수는 입력 이미지와 모델 환경에 따라 달라집니다.

## 6. 프로젝트 구조

```text
AI_Image_Classifier/
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── src/
│   ├── __init__.py
│   └── classifier.py
├── tests/
│   └── test_utils.py
└── examples/
    └── README.md
```

## 7. 테스트

기본 입력 처리 테스트:
```bash
python -m unittest discover -s tests -v
```

## 8. 참고 자료

- Hugging Face Transformers 문서: https://huggingface.co/docs/transformers
- CLIP 모델 카드: https://huggingface.co/openai/clip-vit-base-patch32
- CLIP 논문: https://arxiv.org/abs/2103.00020
- PyTorch 설치 안내: https://pytorch.org/get-started/locally/

## 9. 라이선스

본 프로젝트의 소스 코드는 MIT License를 따릅니다. 사용한 사전 학습 모델의 이용 조건은 모델 카드에서 별도로 확인해야 합니다.

## 10. 개발자

- 개인 프로젝트
- 개발 및 관리: 본인
