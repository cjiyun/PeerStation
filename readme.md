# The following practice code is intended for educational purposes only. For contact :  audit@korea.ac.kr, Sungryel Lim Ph.D

# This practice code is not a completed commercial version but has been developed for educational purposes; supplementation is required depending on the deployment objective for use as a commercial service.

# 프로젝트 구조도

## 시스템 아키텍처

```mermaid
graph TB
    Client[Client / Browser]

    subgraph Frontend
        Vue[Vue.js Frontend<br/>localhost:3000]
    end

    subgraph Gateway_Layer["Gateway Layer"]
        Gateway[API Gateway<br/>:8080]
    end

    subgraph Auth["Auth Layer"]
        AuthServer[Auth Server<br/>:9000<br/>OAuth2 / JWT]
    end

    subgraph Discovery["Service Discovery"]
        Eureka[Eureka Server<br/>:8761]
    end

    subgraph Microservices["Microservices"]
        UserSvc[User Service<br/>:8081]
        CourseSvc[Course Service<br/>:8082]
        EnrollmentSvc[Enrollment Service<br/>:8083]
        PaymentSvc[Payment Service<br/>:8084]
        RecommendSvc[Recommend Service<br/>:8085]
    end

    subgraph Infra["Infrastructure"]
        MariaDB[(MariaDB<br/>:3379)]
        Kafka[(Kafka<br/>:9092)]
    end

    Client -->|HTTP| Vue
    Vue -->|REST API| Gateway
    Gateway -->|JWT 검증| AuthServer
    Gateway --> UserSvc
    Gateway --> CourseSvc
    Gateway --> EnrollmentSvc
    Gateway --> PaymentSvc
    Gateway --> RecommendSvc

    UserSvc -.등록.-> Eureka
    CourseSvc -.등록.-> Eureka
    EnrollmentSvc -.등록.-> Eureka
    PaymentSvc -.등록.-> Eureka
    RecommendSvc -.등록.-> Eureka
    Gateway -.등록.-> Eureka
    AuthServer -.등록.-> Eureka

    UserSvc --> MariaDB
    CourseSvc --> MariaDB
    EnrollmentSvc --> MariaDB
    PaymentSvc --> MariaDB
    AuthServer --> MariaDB
    RecommendSvc -->|조회| CourseSvc
    RecommendSvc -->|조회| EnrollmentSvc

    EnrollmentSvc <-->|이벤트| Kafka
    PaymentSvc <-->|이벤트| Kafka
    RecommendSvc <-->|이벤트| Kafka
```

## 서비스 의존성 (depends_on)

```mermaid
flowchart LR
    A[MariaDB<br/>Kafka] --> B[Eureka Server]
    B --> C[Auth Server]
    C --> D[API Gateway]
    C --> E[User Service]
    C --> F[Course Service]
    C --> G[Enrollment Service]
    C --> H[Payment Service]
    F --> I[Recommend Service]
    G --> I
    D --> E
    D --> F
    D --> G
    D --> H
    D --> I
```

## 디렉토리 구조

```mermaid
graph LR
    Root[msa-lecture]
    Root --> Docker[docker-compose.yml]
    Root --> InitDB[init-db/]
    Root --> InfraImg[infra-images.tar]
    Root --> VueFE[vue-frontend/]
    Root --> EurekaSrv[eureka-server/]
    Root --> UserSrv[user-service/]
    Root --> CourseSrv[course-service/]
    Root --> EnrollSrv[enrollment-service/]
    Root --> PaySrv[payment-service/]
    Root --> RecSrv[recommend-service/]
```

# 전체 백엔드 기동 순서 (depends_on 기반)
MariaDB / Kafka (인프라)
  → Eureka (서비스 등록)
    → Auth Server (인증)
      → API Gateway + 4개 서비스
        → Recommend Service

# 공통 이미지 파일 로드 (API Gateway, Auth Server)
docker load -i infra-images.tar

# msa-lecture/auth-server:1.0 등 태그 확인
docker images

## 프로젝트 루트에서 (초기 트러블슈팅/리빌드 고려, 캐시 없이 빌드, 컨테이너는 묶어서 백그라운드로 실행)
docker compose build --no-cache
docker compose up -d

## 또는 한줄로
docker compose build --no-cache && docker compose up -d

# 로그 확인
## 전체 로그 한번에 보기
docker compose logs -f

## 또는 개별 컨테이너 로그 보기
docker compose logs -f [서비스명]

docker compose logs -f mariadb
docker compose logs -f kafka
docker compose logs -f eureka-server
docker compose logs -f auth-server
docker compose logs -f api-gateway
docker compose logs -f user-service
docker compose logs -f course-service
docker compose logs -f enrollment-service
docker compose logs -f payment-service
docker compose logs -f recommend-service

# 전체 종료 (또는 컨테이너 빌드 중, 실패 시에 기존 컨테이너 정리)
docker compose down

# 서버 기동 상태 확인
http://localhost:8761/

# 로컬에서 빌드(미리 빌드된 이미지) 실행하기

MSA 개발 실습을 위해 빌드 시에 라이브러리 등 다운로드가 발생합니다.
외부로 나가는 공인 IP가 하나이기 때문에, 약 150명이 빌드 시에 하나의 IP로 접속이 많아 일부 접속 제한이 걸릴 수 있습니다.
다음 절차대로 진행하면 외부 다운로드 없이 로컬에서 빌드(미리 빌드된 이미지를 로드)하여 실행할 수 있습니다.

0. 배포받은 파일들을 `msa-lecture` 프로젝트 폴더로 이동합니다.

1. 기존 `docker-compose.yml` 백업합니다.
```bash
mv docker-compose.yml docker-compose.build.yml
```

2. 배포받은 로컬용 파일을 `docker-compose.yml`로 변경합니다.
```bash
mv docker-compose.local.yml docker-compose.yml
```

3. 배포받은 분할 이미지 파일들을 하나의 tar.gz로 합칩니다.
```bash
cat msa-lecture-images.part* > msa-lecture-images.tar.gz
```

4. Docker 이미지 파일을 불러옵니다. (Microservices)
```bash
docker load -i msa-lecture-images.tar.gz
```

5. 공통 이미지 파일을 로딩합니다. (Auth Server, API Gateway, Kafka)
```bash
docker load -i infra-images.tar
```

6. 모든 이미지들이 정상적으로 등록됐는지 확인합니다.
```bash
docker image ls
```

7. 이미지를 다시 빌드하지 않고 서비스를 실행합니다.
```bash
docker compose up -d --no-build --pull never
```

## 주의
다음 명령은 **실행하지 않습니다.** (외부 네트워크에서 다시 빌드/다운로드가 발생합니다.)
```bash
docker compose build
docker compose up -d --build
```

## 포트 충돌 안내
이번 프로젝트에서는 MariaDB 컨테이너가 `3379` 포트를 사용합니다.
다른 수업에서 `3379` 포트를 사용하는 MariaDB 컨테이너를 이미 실행 중이라면 포트 충돌이 발생할 수 있으므로, 기존 컨테이너를 중지한 후 프로젝트를 실행해 주시기 바랍니다.

# 프론트엔드 실행
## 로컬 실행 방법
cd vue-frontend
npm install
npm run dev

## 브라우저에서 접속
http://localhost:3000 
