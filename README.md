# 04-pjt 인증 페이지 구현

AI 기반 도서 분석과 창작 지원 통합 솔루션 서비스 **ThRead**의 인증 시스템과 도서 CRUD를 구현한 Django 프로젝트입니다.

## 개발 환경

| 구분 | 내용 |
| --- | --- |
| 언어 | Python 3.11, HTML, CSS |
| 프레임워크 | Django 5.2 |
| 스타일링 | Bootstrap 5.3 |
| 도구 | Visual Studio Code, Google Chrome |

## 실행 방법

```bash
python -m venv venv
source venv/Scripts/activate      # macOS: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

브라우저에서 `http://127.0.0.1:8000/` 에 접속하면 도서 목록 페이지로 이동합니다.

## 프로젝트 구조

```text
04-pjt/
├── mypjt/              # 프로젝트 설정 (settings.py, urls.py)
├── accounts/           # 회원 앱
│   ├── models.py       # User (AbstractUser 상속)
│   ├── forms.py        # CustomUserCreationForm, CustomUserChangeForm
│   ├── views.py        # login, logout, signup, update, delete, change_password
│   └── templates/accounts/
├── books/              # 도서 앱
│   ├── models.py       # Book
│   ├── forms.py        # BookForm
│   ├── views.py        # index, create, detail, update, delete
│   └── templates/books/
├── templates/
│   └── base.html       # 공통 Navbar
├── requirements.txt
└── manage.py
```

## 주요 기능

### accounts 앱

| 요구사항 | 기능 | URL | 허용 Method | 설명 |
| --- | --- | --- | --- | --- |
| F402 | User 모델 | - | - | `AbstractUser`를 상속한 커스텀 User 모델 |
| F403 | Form | - | - | `UserCreationForm`, `UserChangeForm`을 상속한 커스텀 Form, 로그인과 비밀번호 변경은 Django 기본 Form 사용 |
| F406 | login | `/accounts/login/` | GET, POST | `AuthenticationForm`으로 검증 후 세션 생성 |
| F407 | logout | `/accounts/logout/` | POST | 세션 삭제 후 홈으로 이동 |
| F408 | signup | `/accounts/signup/` | GET, POST | 회원 생성 후 자동 로그인 |
| F409 | update | `/accounts/update/` | GET, POST | 이메일, 성, 이름만 수정 가능하도록 필드 제한 |
| F410 | delete | `/accounts/delete/` | POST | 회원 삭제 후 로그아웃 |
| F411 | change_password | `/accounts/password/` | GET, POST | `update_session_auth_hash`로 변경 후에도 로그인 유지 |

### books 앱

| 요구사항 | 기능 | URL | 허용 Method | 설명 |
| --- | --- | --- | --- | --- |
| F404 | Book 모델 | - | - | 제목, 설명, 회원 리뷰 평점(0~10), 저자 |
| F405 | BookForm | - | - | `ModelForm`으로 검증과 저장 처리 |
| F412 | index | `/books/` | GET | 전체 도서 카드 목록 |
| F413 | create | `/books/create/` | GET, POST | 로그인 사용자만 등록, 저장 후 상세 페이지로 이동 |
| F414 | detail | `/books/<pk>/` | GET | 도서 정보, 수정/삭제/뒤로가기 버튼 |
| F415 | update | `/books/<pk>/update/` | GET, POST | 기존 데이터가 채워진 폼으로 수정 |
| F416 | delete | `/books/<pk>/delete/` | POST | 삭제 후 목록으로 이동 |

### 공통

- **Navbar (F401)**: `base.html`에서 모든 페이지에 동일하게 출력되며, 로그인 여부에 따라 메뉴가 바뀝니다.
  - 비로그인: INDEX, LOGIN, SIGNUP
  - 로그인: INDEX, CREATE, 회원정보 수정, 회원탈퇴, LOGOUT
- **URL 구성 (NF401)**: `app_name`과 `name`을 지정하고 템플릿에서 `{% url %}` 태그로 주소를 불러, URL이 바뀌어도 urls.py만 수정하면 되도록 구성했습니다.
- **HTTP Method 제한 (NF402)**: `require_safe`, `require_POST`, `require_http_methods` 데코레이터로 허용된 Method만 처리합니다.

## 실행 결과

| 요구사항 | 화면 |
| --- | --- |
| F406 로그인 | ![login](images/login.png) |
| F406 로그인 전후 Navbar | ![navbar](images/navbar.png) |
| F408 회원가입 | ![signup](images/signup.png) |
| F409 회원정보 수정 | ![update](images/user_update.png) |
| F411 비밀번호 변경 | ![password](images/password.png) |
| F412 도서 목록 | ![index](images/index.png) |
| F413 도서 등록 | ![create](images/create.png) |
| F414 도서 상세 | ![detail](images/detail.png) |
| F415 도서 수정 | ![book_update](images/book_update.png) |

> 캡처 이미지는 `images/` 폴더에 위 파일명으로 저장했습니다.

## 학습 내용

### 1. 커스텀 User 모델을 처음부터 쓰는 이유
Django 기본 User 대신 `AbstractUser`를 상속한 모델을 만들고 `AUTH_USER_MODEL = 'accounts.User'`로 지정했다. 이 설정은 첫 `migrate` 전에 해야 하며, 나중에 바꾸면 DB와 migration 파일을 모두 지우고 다시 만들어야 한다. 처음부터 커스텀 모델로 시작하면 이후 필드를 추가하기 쉽다.

### 2. Form마다 다른 인자 순서
- `AuthenticationForm(request, request.POST)`: 첫 번째 인자가 `request`
- `PasswordChangeForm(request.user, request.POST)`: 첫 번째 인자가 `user`
- `ModelForm(request.POST, instance=객체)`: `instance`가 있으면 생성이 아니라 수정

### 3. 비밀번호 변경 후 로그인 유지
비밀번호가 바뀌면 기존 세션의 인증 정보가 맞지 않아 자동으로 로그아웃된다. `update_session_auth_hash(request, user)`로 세션을 갱신해 로그인 상태를 유지했다.

### 4. CSRF 토큰과 POST 전용 동작
로그아웃, 회원탈퇴, 도서 삭제처럼 데이터를 바꾸는 동작은 `<a>` 링크(GET)가 아니라 POST form으로 보내야 한다. POST form 안에 `{% csrf_token %}`이 없으면 403 에러가 발생한다.

### 5. `login_required`와 POST 전용 view
`@login_required`는 비로그인 사용자를 로그인 페이지로 보낸 뒤 원래 주소로 GET 요청을 보낸다. POST만 허용하는 view에 붙이면 405 에러가 나므로, 함수 안에서 `request.user.is_authenticated`로 직접 확인했다.

## 트러블슈팅

| 문제 | 원인 | 해결 |
| --- | --- | --- |
| 삭제 시 403 CSRF token missing | 삭제 form 안에 `{% csrf_token %}` 누락 | form 태그 안쪽에 추가 |
| 로그아웃 링크 클릭 시 405 | POST 전용 view를 `<a>` 태그로 호출 | POST form + 버튼으로 변경 |
| 회원정보 수정의 비밀번호 변경 링크가 404 | Django 5.1부터 이 링크가 현재 주소 기준 `../password/`로 바뀌어 `/accounts/password/`로 이동함 | 비밀번호 변경 URL을 accounts 앱의 `password/`로 등록 |

## 느낀 점

- Django가 제공하는 인증 Form과 함수를 활용하니 로그인, 회원가입, 비밀번호 변경을 적은 코드로 안전하게 구현할 수 있었다.
- 같은 view 함수 안에서 GET은 화면 제공, POST는 데이터 처리로 나누는 패턴이 모든 기능에 반복된다는 것을 체감했다.
- CSRF 에러와 405 에러를 직접 겪으면서 HTTP Method와 보안 설정이 왜 필요한지 이해할 수 있었다.
