# 🔥 MediaCrawler - 멀티 플랫폼 미디어 크롤러 🕷️

<div align="center">

[![GitHub Stars](https://img.shields.io/github/stars/NanmiCoder/MediaCrawler?style=social)](https://github.com/NanmiCoder/MediaCrawler/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/NanmiCoder/MediaCrawler?style=social)](https://github.com/NanmiCoder/MediaCrawler/network/members)
[![License](https://img.shields.io/github/license/NanmiCoder/MediaCrawler)](https://github.com/NanmiCoder/MediaCrawler/blob/main/LICENSE)

</div>

> **⚠️ 면책 조항:**
>
> 본 프로젝트는 **학습 및 연구 목적으로만** 사용해야 합니다. 상업적 용도로 사용하거나 대규모 크롤링을 수행하는 것은 금지되어 있습니다. 사용자는 관련 법규를 준수해야 하며, 본 프로젝트 사용으로 인한 모든 법적 책임은 사용자에게 있습니다.

## 📖 프로젝트 소개

MediaCrawler는 **다중 플랫폼 미디어 데이터 수집 도구**로, 다음과 같은 플랫폼의 공개 정보를 크롤링할 수 있습니다:

- **小红书 (샤오홍슈)** - xhs
- **抖音 (도우인)** - dy
- **快手 (쿠아이쇼우)** - ks
- **哔哩哔哩 (Bilibili)** - bili
- **微博 (웨이보)** - wb
- **百度贴吧 (바이두 티에바)** - tieba
- **知乎 (즈후)** - zhihu

### 🔧 기술 원리

- **핵심 기술**: [Playwright](https://playwright.dev/) 브라우저 자동화 프레임워크를 사용하여 로그인 상태 저장
- **JS 역공학 불필요**: 로그인 상태가 유지된 브라우저 컨텍스트 환경을 활용하여 JS 표현식으로 서명 파라미터 획득
- **장점**: 복잡한 암호화 알고리즘 역공학이 필요 없어 기술 진입 장벽이 낮음

## ✨ 주요 기능

| 플랫폼 | 키워드 검색 | 특정 게시물 크롤링 | 2차 댓글 | 크리에이터 홈페이지 | 로그인 상태 캐시 | IP 프록시 풀 | 댓글 워드클라우드 |
| ------ | ----------- | ------------------ | -------- | ------------------- | ---------------- | ------------ | ----------------- |
| 小红书 | ✅          | ✅                 | ✅       | ✅                  | ✅               | ✅           | ✅                |
| 抖音   | ✅          | ✅                 | ✅       | ✅                  | ✅               | ✅           | ✅                |
| 快手   | ✅          | ✅                 | ✅       | ✅                  | ✅               | ✅           | ✅                |
| B站    | ✅          | ✅                 | ✅       | ✅                  | ✅               | ✅           | ✅                |
| 微博   | ✅          | ✅                 | ✅       | ✅                  | ✅               | ✅           | ✅                |
| 贴吧   | ✅          | ✅                 | ✅       | ✅                  | ✅               | ✅           | ✅                |
| 知乎   | ✅          | ✅                 | ✅       | ✅                  | ✅               | ✅           | ✅                |

## 🚀 설치 및 설정

### 📋 사전 요구사항

#### 1. uv 설치 (권장)

uv는 빠르고 정확한 Python 패키지 관리 도구입니다.

- **설치 가이드**: [uv 공식 설치 문서](https://docs.astral.sh/uv/getting-started/installation)
- **설치 확인**: `uv --version` 명령어로 버전 확인

#### 2. Node.js 설치

프로젝트는 Node.js가 필요합니다.

- **다운로드**: https://nodejs.org/en/download/
- **버전 요구사항**: >= 16.0.0

#### 3. Python 패키지 설치

```bash
# 프로젝트 디렉토리로 이동
cd MediaCrawler

# uv를 사용하여 의존성 설치
uv sync
```

#### 4. 브라우저 드라이버 설치

```bash
# Playwright 브라우저 드라이버 설치
uv run playwright install
```

## 📚 사용 방법

### 기본 명령어 구조

```bash
uv run main.py [옵션]
```

### 명령줄 파라미터 상세 설명

#### 🔹 기본 설정 파라미터

##### `--platform` (플랫폼 선택)

크롤링할 미디어 플랫폼을 지정합니다.

**사용 가능한 값:**

- `xhs` - 小红书 (샤오홍슈)
- `dy` - 抖音 (도우인)
- `ks` - 快手 (쿠아이쇼우)
- `bili` - 哔哩哔哩 (Bilibili)
- `wb` - 微博 (웨이보)
- `tieba` - 百度贴吧 (바이두 티에바)
- `zhihu` - 知乎 (즈후)

**예시:**

```bash
uv run main.py --platform xhs --lt qrcode --type search
```

##### `--lt` (로그인 방식)

로그인 방법을 지정합니다.

**사용 가능한 값:**

- `qrcode` - QR 코드 스캔 로그인 (권장)
- `phone` - 전화번호 로그인
- `cookie` - Cookie를 사용한 로그인

**예시:**

```bash
uv run main.py --platform xhs --lt qrcode --type search
```

##### `--type` (크롤링 타입)

크롤링 방식을 지정합니다.

**사용 가능한 값:**

- `search` - 키워드 검색으로 게시물 크롤링
- `detail` - 지정된 게시물 ID/URL 목록에서 특정 게시물 크롤링
- `creator` - 지정된 크리에이터의 홈페이지 전체 크롤링

**예시:**

```bash
# 키워드 검색
uv run main.py --platform xhs --lt qrcode --type search

# 특정 게시물 크롤링
uv run main.py --platform xhs --lt qrcode --type detail

# 크리에이터 홈페이지 크롤링
uv run main.py --platform xhs --lt qrcode --type creator
```

##### `--keywords` (검색 키워드)

검색할 키워드를 지정합니다. 여러 키워드는 쉼표로 구분합니다.

**예시:**

```bash
uv run main.py --platform xhs --lt qrcode --type search --keywords "Python,编程"
```

##### `--start` (시작 페이지)

크롤링을 시작할 페이지 번호를 지정합니다. 기본값은 1입니다.

**예시:**

```bash
uv run main.py --platform xhs --lt qrcode --type search --start 2
```

#### 🔹 댓글 설정 파라미터

##### `--get_comment` (1차 댓글 크롤링)

`ENABLE_GET_COMMENTS=True`

1차 댓글을 크롤링할지 여부를 지정합니다.

**사용 가능한 값:**

- `yes`, `true`, `t`, `y`, `1` - 댓글 크롤링 활성화
- `no`, `false`, `f`, `n`, `0` - 댓글 크롤링 비활성화

**예시:**

```bash
uv run main.py --platform xhs --lt qrcode --type search --get_comment yes
```

##### `--get_sub_comment` (2차 댓글 크롤링)

2차 댓글(대댓글)을 크롤링할지 여부를 지정합니다.

**사용 가능한 값:**

- `yes`, `true`, `t`, `y`, `1` - 2차 댓글 크롤링 활성화
- `no`, `false`, `f`, `n`, `0` - 2차 댓글 크롤링 비활성화

**예시:**

```bash
uv run main.py --platform xhs --lt qrcode --type search --get_sub_comment yes
```

#### 🔹 데이터 저장 파라미터

##### `--save_data_option` (데이터 저장 형식)

크롤링한 데이터를 저장할 형식을 지정합니다.

**사용 가능한 값:**

- `json` - JSON 파일로 저장 (기본값)
- `csv` - CSV 파일로 저장
- `sqlite` - SQLite 데이터베이스로 저장 (권장, 중복 제거 기능 포함)
- `db` - MySQL 데이터베이스로 저장

**예시:**

```bash
# JSON 파일로 저장
uv run main.py --platform xhs --lt qrcode --type search --save_data_option json

# SQLite 데이터베이스로 저장
uv run main.py --platform xhs --lt qrcode --type search --save_data_option sqlite
```

##### `--init_db` (데이터베이스 초기화)

데이터베이스 테이블 구조를 초기화합니다. 이 옵션을 사용할 때는 다른 옵션을 함께 사용하지 않습니다.

**사용 가능한 값:**

- `sqlite` - SQLite 데이터베이스 초기화
- `mysql` - MySQL 데이터베이스 초기화

**예시:**

```bash
# SQLite 데이터베이스 초기화
uv run main.py --init_db sqlite

# MySQL 데이터베이스 초기화
uv run main.py --init_db mysql
```

#### 🔹 계정 설정 파라미터

##### `--cookies` (Cookie 값)

Cookie 로그인 방식을 사용할 때 Cookie 값을 지정합니다.

**예시:**

```bash
uv run main.py --platform xhs --lt cookie --cookies "your_cookie_string_here"
```

### 도움말 확인

모든 파라미터와 옵션을 확인하려면:

```bash
uv run main.py --help
```

## 🔐 플랫폼별 로그인 방법

### 1. 小红书 (샤오홍슈) - xhs

#### QR 코드 로그인 (권장)

```bash
uv run main.py --platform xhs --lt qrcode --type search
```

**절차:**

1. 명령어 실행 후 QR 코드가 표시됩니다
2. 小红书 앱을 열고 QR 코드를 스캔합니다
3. 앱에서 로그인을 확인합니다
4. 로그인 성공 후 자동으로 크롤링이 시작됩니다

**주의사항:**

- QR 코드 로그인이 계속 실패하는 경우, 브라우저를 열고 슬라이더 검증을 수동으로 통과해야 할 수 있습니다
- `config/base_config.py`에서 `HEADLESS = False`로 설정하면 브라우저가 열립니다

#### 전화번호 로그인

```bash
uv run main.py --platform xhs --lt phone --type search
```

**절차:**

1. 브라우저가 열리면 전화번호를 입력합니다
2. 인증 코드를 입력합니다
3. 로그인 완료 후 크롤링이 시작됩니다

#### Cookie 로그인

```bash
uv run main.py --platform xhs --lt cookie --cookies "your_cookie_string" --type search
```

**Cookie 획득 방법:**

1. 브라우저에서 小红书 웹사이트에 로그인합니다
2. 개발자 도구(F12)를 엽니다
3. Application/Storage 탭에서 Cookies를 확인합니다
4. 필요한 Cookie 값을 복사하여 사용합니다

### 2. 抖音 (도우인) - dy

#### QR 코드 로그인 (권장)

```bash
uv run main.py --platform dy --lt qrcode --type search
```

**절차:**

1. 명령어 실행 후 QR 코드가 표시됩니다
2. 抖音 앱을 열고 QR 코드를 스캔합니다
3. 로그인 성공 후 크롤링이 시작됩니다

**주의사항:**

- QR 코드 로그인 후 전화번호 인증이 나타날 수 있습니다
- 이 경우 브라우저를 열고 수동으로 인증을 통과한 후 다시 시도해야 합니다

#### 전화번호 로그인

```bash
uv run main.py --platform dy --lt phone --type search
```

#### Cookie 로그인

```bash
uv run main.py --platform dy --lt cookie --cookies "your_cookie_string" --type search
```

### 3. 快手 (쿠아이쇼우) - ks

#### QR 코드 로그인

```bash
uv run main.py --platform ks --lt qrcode --type search
```

#### 전화번호 로그인

```bash
uv run main.py --platform ks --lt phone --type search
```

#### Cookie 로그인

```bash
uv run main.py --platform ks --lt cookie --cookies "your_cookie_string" --type search
```

### 4. 哔哩哔哩 (Bilibili) - bili

#### QR 코드 로그인

```bash
uv run main.py --platform bili --lt qrcode --type search
```

**절차:**

1. QR 코드를 Bilibili 앱으로 스캔합니다
2. 로그인 확인 후 크롤링이 시작됩니다

#### 전화번호 로그인

```bash
uv run main.py --platform bili --lt phone --type search
```

#### Cookie 로그인

```bash
uv run main.py --platform bili --lt cookie --cookies "your_cookie_string" --type search
```

**필요한 Cookie:**

- `SESSDATA`
- `DedeUserID`

### 5. 微博 (웨이보) - wb

#### QR 코드 로그인

```bash
uv run main.py --platform wb --lt qrcode --type search
```

#### 전화번호 로그인

```bash
uv run main.py --platform wb --lt phone --type search
```

#### Cookie 로그인

```bash
uv run main.py --platform wb --lt cookie --cookies "your_cookie_string" --type search
```

**필요한 Cookie:**

- `SSOLoginState`
- `WBPSESS`

### 6. 百度贴吧 (바이두 티에바) - tieba

#### QR 코드 로그인

```bash
uv run main.py --platform tieba --lt qrcode --type search
```

#### 전화번호 로그인

```bash
uv run main.py --platform tieba --lt phone --type search
```

#### Cookie 로그인

```bash
uv run main.py --platform tieba --lt cookie --cookies "your_cookie_string" --type search
```

### 7. 知乎 (즈후) - zhihu

#### QR 코드 로그인

```bash
uv run main.py --platform zhihu --lt qrcode --type search
```

**주의사항:**

- 知乎의 검색 API는 검색 페이지를 열어야만 접근 가능합니다
- 로그인 후 검색 페이지로 자동 이동하는 과정이 약 5초 정도 소요됩니다

#### Cookie 로그인

```bash
uv run main.py --platform zhihu --lt cookie --cookies "your_cookie_string" --type search
```

**필요한 Cookie:**

- `z_c0`

**참고:** 知乎는 전화번호 로그인을 지원하지 않습니다.

## ⚙️ 설정 파일 설명

### 기본 설정 파일: `config/base_config.py`

주요 설정 항목:

```python
# 플랫폼 선택
PLATFORM = "xhs"  # xhs | dy | ks | bili | wb | tieba | zhihu

# 검색 키워드 (쉼표로 구분)
KEYWORDS = "编程副业,编程兼职"

# 로그인 방식
LOGIN_TYPE = "qrcode"  # qrcode | phone | cookie

# 크롤링 타입
CRAWLER_TYPE = "search"  # search | detail | creator

# IP 프록시 사용 여부
ENABLE_IP_PROXY = False

# 브라우저 헤드리스 모드 (True: 브라우저 안 열림, False: 브라우저 열림)
HEADLESS = False

# 로그인 상태 저장 여부
SAVE_LOGIN_STATE = True

# CDP 모드 활성화 (기존 Chrome/Edge 브라우저 사용)
ENABLE_CDP_MODE = True

# 데이터 저장 형식
SAVE_DATA_OPTION = "json"  # csv | db | json | sqlite

# 크롤링할 게시물 수
CRAWLER_MAX_NOTES_COUNT = 15

# 댓글 크롤링 활성화
ENABLE_GET_COMMENTS = True

# 1차 댓글 크롤링 개수 (게시물당)
CRAWLER_MAX_COMMENTS_COUNT_SINGLENOTES = 10

# 2차 댓글 크롤링 활성화
ENABLE_GET_SUB_COMMENTS = False

# 크롤링 간격 (초)
CRAWLER_MAX_SLEEP_SEC = 2
```

### 플랫폼별 설정 파일

#### 小红书 설정: `config/xhs_config.py`

```python
# 정렬 타입
SORT_TYPE = "popularity_descending"

# 특정 노트 URL 목록 (detail 타입 사용 시)
XHS_SPECIFIED_NOTE_URL_LIST = [
    "https://www.xiaohongshu.com/explore/64b95d01000000000c034587?xsec_token=..."
]

# 크리에이터 URL 목록 (creator 타입 사용 시)
XHS_CREATOR_ID_LIST = [
    "https://www.xiaohongshu.com/user/profile/5f58bd990000000001003753?xsec_token=..."
]
```

**중요:** URL에 `xsec_token` 파라미터가 반드시 포함되어야 합니다.

#### 抖音 설정: `config/dy_config.py`

```python
# 특정 비디오 URL 목록 (다양한 형식 지원)
DY_SPECIFIED_ID_LIST = [
    "https://www.douyin.com/video/7525538910311632128",
    "https://v.douyin.com/drIPtQ_WPWY/",
    "7280854932641664319"  # 순수 비디오 ID
]

# 크리에이터 URL 목록
DY_CREATOR_ID_LIST = [
    "https://www.douyin.com/user/MS4wLjABAAAATJPY7LAlaa5X-c8uNdWkvz0jUGgpw4eeXIwu_8BhvqE",
    "MS4wLjABAAAATJPY7LAlaa5X-c8uNdWkvz0jUGgpw4eeXIwu_8BhvqE"  # sec_user_id
]
```

#### Bilibili 설정: `config/bilibili_config.py`

```python
# 특정 비디오 URL 목록
BILI_SPECIFIED_ID_LIST = [
    "https://www.bilibili.com/video/BV1dwuKzmE26/",
    "BV1d54y1g7db"  # BV 번호
]

# 크리에이터 URL 목록
BILI_CREATOR_ID_LIST = [
    "https://space.bilibili.com/434377496",
    "20813884"  # UID
]

# 비디오 품질 설정
BILI_QN = 80  # 16=360p, 32=480p, 64=720p, 80=1080p, 120=4K
```

#### 微博 설정: `config/weibo_config.py`

```python
# 검색 타입
WEIBO_SEARCH_TYPE = "popular"  # default | real_time | popular | video

# 특정 웨이보 ID 목록
WEIBO_SPECIFIED_ID_LIST = [
    "4982041758140155"
]

# 크리에이터 ID 목록
WEIBO_CREATOR_ID_LIST = [
    "5533390220"
]
```

#### 快手 설정: `config/ks_config.py`

```python
# 특정 비디오 URL 목록
KS_SPECIFIED_ID_LIST = [
    "https://www.kuaishou.com/short-video/3x3zxz4mjrsc8ke",
    "3xf8enb8dbj6uig"  # 순수 비디오 ID
]

# 크리에이터 URL 목록
KS_CREATOR_ID_LIST = [
    "https://www.kuaishou.com/profile/3x84qugg4ch9zhs",
    "3x4sm73aye7jq7i"  # 순수 user_id
]
```

#### 贴吧 설정: `config/tieba_config.py`

```python
# 특정 티에바 ID 목록
TIEBA_SPECIFIED_ID_LIST = []

# 티에바 이름 목록
TIEBA_NAME_LIST = [
    "盗墓笔记"
]

# 크리에이터 URL 목록
TIEBA_CREATOR_URL_LIST = [
    "https://tieba.baidu.com/home/main/?id=tb.1.7f139e2e.6CyEwxu3VJruH_-QqpCi6g"
]
```

#### 知乎 설정: `config/zhihu_config.py`

```python
# 특정 콘텐츠 URL 목록
ZHIHU_SPECIFIED_ID_LIST = [
    "https://www.zhihu.com/question/826896610/answer/4885821440",  # 답변
    "https://zhuanlan.zhihu.com/p/673461588",  # 글
    "https://www.zhihu.com/zvideo/1539542068422144000"  # 비디오
]

# 크리에이터 URL 목록
ZHIHU_CREATOR_URL_LIST = [
    "https://www.zhihu.com/people/yd1234567"
]
```

## 💾 데이터 저장 위치

### JSON 파일 저장 (기본값)

데이터는 다음 경로에 저장됩니다:

```
data/{플랫폼명}/{저장형식}/{크롤러타입}_{데이터타입}_{날짜}.{확장자}
```

**예시:**

```
data/xhs/json/search_contents_2025-11-11.json
data/xhs/json/search_comments_2025-11-11.json
```

### CSV 파일 저장

```bash
uv run main.py --platform xhs --lt qrcode --type search --save_data_option csv
```

저장 위치:

```
data/xhs/csv/search_contents_2025-11-11.csv
data/xhs/csv/search_comments_2025-11-11.csv
```

### SQLite 데이터베이스 저장 (권장)

**1단계: 데이터베이스 초기화**

```bash
uv run main.py --init_db sqlite
```

**2단계: 데이터 저장**

```bash
uv run main.py --platform xhs --lt qrcode --type search --save_data_option sqlite
```

저장 위치:

```
database/sqlite_tables.db
```

**장점:**

- 중복 제거 기능 포함
- 관계형 데이터베이스로 쿼리 가능
- 서버 불필요

### MySQL 데이터베이스 저장

**1단계: MySQL 데이터베이스 생성**

```sql
CREATE DATABASE media_crawler;
```

**2단계: 데이터베이스 초기화**

```bash
uv run main.py --init_db mysql
```

**3단계: 환경 변수 설정**

`config/db_config.py`에서 설정하거나 환경 변수로 설정:

```bash
export MYSQL_DB_HOST=localhost
export MYSQL_DB_PORT=3306
export MYSQL_DB_USER=root
export MYSQL_DB_PWD=your_password
export MYSQL_DB_NAME=media_crawler
```

**4단계: 데이터 저장**

```bash
uv run main.py --platform xhs --lt qrcode --type search --save_data_option db
```

## 📝 사용 예시

### 예시 1: 小红书 키워드 검색

```bash
# 기본 사용 (JSON 저장)
uv run main.py --platform xhs --lt qrcode --type search --keywords "Python,编程"

# SQLite에 저장하며 댓글도 크롤링
uv run main.py --platform xhs --lt qrcode --type search --keywords "Python" --save_data_option sqlite --get_comment yes
```

### 예시 2: 특정 게시물 크롤링

**1단계: 설정 파일 수정**

`config/xhs_config.py` 파일을 열고:

```python
XHS_SPECIFIED_NOTE_URL_LIST = [
    "https://www.xiaohongshu.com/explore/64b95d01000000000c034587?xsec_token=AB0EFqJvINCkj6xOCKCQgfNNh8GdnBC_6XecG4QOddo3Q=&xsec_source=pc_cfeed"
]
```

**2단계: 크롤링 실행**

```bash
uv run main.py --platform xhs --lt qrcode --type detail
```

### 예시 3: 크리에이터 홈페이지 크롤링

**1단계: 설정 파일 수정**

`config/xhs_config.py` 파일을 열고:

```python
XHS_CREATOR_ID_LIST = [
    "https://www.xiaohongshu.com/user/profile/5f58bd990000000001003753?xsec_token=ABYVg1evluJZZzpMX-VWzchxQ1qSNVW3r-jOEnKqMcgZw=&xsec_source=pc_search"
]
```

**2단계: 크롤링 실행**

```bash
uv run main.py --platform xhs --lt qrcode --type creator
```

### 예시 4: 抖音 비디오 크롤링

```bash
# 키워드 검색
uv run main.py --platform dy --lt qrcode --type search --keywords "Python教程"

# 특정 비디오 크롤링 (config/dy_config.py에 URL 설정 필요)
uv run main.py --platform dy --lt qrcode --type detail
```

### 예시 5: Bilibili 크롤링

```bash
# 키워드 검색
uv run main.py --platform bili --lt qrcode --type search --keywords "Python"

# 특정 비디오 크롤링
uv run main.py --platform bili --lt qrcode --type detail
```

## 🔧 고급 설정

### CDP 모드 (Chrome DevTools Protocol)

CDP 모드는 사용자의 기존 Chrome/Edge 브라우저를 사용하여 더 나은 탐지 회피 기능을 제공합니다.

**설정:**

```python
# config/base_config.py
ENABLE_CDP_MODE = True
CDP_DEBUG_PORT = 9222
CDP_HEADLESS = False
```

**장점:**

- 실제 브라우저 환경 사용
- 사용자의 확장 프로그램, 쿠키, 설정 포함
- 탐지 위험 감소

### IP 프록시 설정

**1단계: 프록시 활성화**

```python
# config/base_config.py
ENABLE_IP_PROXY = True
IP_PROXY_POOL_COUNT = 2
IP_PROXY_PROVIDER_NAME = "kuaidaili"  # kuaidaili | wandouhttp
```

**2단계: 프록시 제공자 설정**

프록시 제공자에 따라 `proxy/providers/` 디렉토리의 설정 파일을 수정해야 합니다.

### 댓글 워드클라우드 생성

**설정:**

```python
# config/base_config.py
ENABLE_GET_WORDCLOUD = True
STOP_WORDS_FILE = "./docs/hit_stopwords.txt"
FONT_PATH = "./docs/STZHONGS.TTF"
```

**사용:**

```bash
uv run main.py --platform xhs --lt qrcode --type search --save_data_option json
```

워드클라우드는 JSON 저장 모드에서만 생성됩니다.

## ⚠️ 주의사항 및 문제 해결

### 일반적인 문제

#### 1. 로그인 실패

**문제:** QR 코드 로그인이 계속 실패합니다.

**해결 방법:**

- `config/base_config.py`에서 `HEADLESS = False`로 설정하여 브라우저를 엽니다
- 브라우저에서 수동으로 슬라이더 검증을 통과합니다
- Cookie 로그인 방식을 사용합니다

#### 2. CDP 모드 실패

**문제:** CDP 모드가 시작되지 않습니다.

**해결 방법:**

- 시스템이 자동으로 표준 Playwright 모드로 전환합니다
- `ENABLE_CDP_MODE = False`로 설정하여 CDP 모드를 비활성화할 수 있습니다

#### 3. 데이터가 저장되지 않음

**문제:** 크롤링은 완료되었지만 데이터가 보이지 않습니다.

**해결 방법:**

- `data/{플랫폼명}/{저장형식}/` 디렉토리를 확인합니다
- 파일명은 `{크롤러타입}_{데이터타입}_{날짜}.{확장자}` 형식입니다

#### 4. 댓글이 크롤링되지 않음

**문제:** 게시물은 크롤링되지만 댓글이 없습니다.

**해결 방법:**

- `--get_comment yes` 파라미터를 추가합니다
- `config/base_config.py`에서 `ENABLE_GET_COMMENTS = True`로 설정합니다

### 로그인 상태 저장

`SAVE_LOGIN_STATE = True`로 설정하면 로그인 상태가 저장되어 다음 실행 시 다시 로그인할 필요가 없습니다.

로그인 상태는 `browser_data/{플랫폼명}_user_data_dir/` 디렉토리에 저장됩니다.

### 크롤링 간격 조정

플랫폼에 과도한 부하를 주지 않도록 크롤링 간격을 조정할 수 있습니다:

```python
# config/base_config.py
CRAWLER_MAX_SLEEP_SEC = 2  # 초 단위
```

## 📊 데이터 구조

### 게시물 데이터 (contents)

JSON 형식 예시:

```json
{
  "note_id": "6909bdfe0000000004021fa5",
  "title": "BTS的狂热男粉丝来了",
  "type": "video",
  "user": {
    "user_id": "67a49d87000000000e01cfcc",
    "nickname": "闲了个娱"
  },
  "interact_info": {
    "liked_count": "61401",
    "comment_count": "587",
    "shared_count": "4500",
    "collected_count": "4213"
  },
  "time": "2025-11-11 13:27:50"
}
```

### 댓글 데이터 (comments)

JSON 형식 예시:

```json
{
  "note_id": "6909bdfe0000000004021fa5",
  "comment_id": "1234567890",
  "content": "정말 좋은 게시물이네요!",
  "user": {
    "user_id": "123456",
    "nickname": "사용자명"
  },
  "like_count": 10,
  "time": "2025-11-11 13:30:00"
}
```

## 🎯 모범 사례

1. **적절한 크롤링 간격 설정**: `CRAWLER_MAX_SLEEP_SEC`를 최소 2초 이상으로 설정
2. **SQLite 사용 권장**: 중복 제거 기능과 쿼리 기능 제공
3. **로그인 상태 저장**: `SAVE_LOGIN_STATE = True`로 설정하여 반복 로그인 방지
4. **댓글 크롤링 제한**: 필요한 경우에만 댓글을 크롤링하여 시간 절약
5. **프록시 사용**: 대규모 크롤링 시 IP 프록시 사용 고려

## 📞 지원 및 문의

- **GitHub Issues**: [프로젝트 Issues 페이지](https://github.com/NanmiCoder/MediaCrawler/issues)
- **문서**: [공식 문서](https://nanmicoder.github.io/MediaCrawler/)

## 📄 라이선스

본 프로젝트는 학습 및 연구 목적으로만 사용해야 합니다. 상업적 용도로 사용하거나 대규모 크롤링을 수행하는 것은 금지되어 있습니다.

---

**⚠️ 면책 조항:** 본 프로젝트 사용자는 관련 법규를 준수해야 하며, 본 프로젝트 사용으로 인한 모든 법적 책임은 사용자에게 있습니다. 플랫폼의 이용약관과 robots.txt 규칙을 준수해야 합니다.
