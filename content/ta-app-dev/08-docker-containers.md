---
title_gu: ડોકર અને કન્ટેનર (Docker & Containerization)
title_en: Docker and Containerization
section: ta-app-dev
order: 8
marks_weight: 4
---

## આ શું છે?
- સમસ્યા: "**મારા કમ્પ્યુટરમાં તો ચાલે છે!**" — બીજા PC માં version જુદું હોય તો એપ ન ચાલે.
- **Container (કન્ટેનર)** = એપ + તેને જોઈતી **બધી ચીજ** (લાઇબ્રેરી, સેટિંગ) **એક ડબ્બામાં**. વહાણના લોખંડના કન્ટેનર જેવું: ટ્રક, ટ્રેન, વહાણ — બધે એકસરખું ચડે.
- **Docker (ડોકર)** = કન્ટેનર બનાવવા-ચલાવવાનું સૌથી જાણીતું સાધન (**2013**, Solomon Hykes; **Go** ભાષામાં).

## નિયમ
### 1. Container vs Virtual Machine (અગત્યનું)

| | **Virtual Machine** | **Container** |
|---|---|---|
| અંદર શું | **પૂરું OS** (Guest OS) | ફક્ત એપ + લાઇબ્રેરી |
| OS kernel | દરેકનો પોતાનો | **Host નો સહિયારો** |
| વજન | **GB** | **MB** |
| શરૂ થવા | **મિનિટ** | **સેકન્ડ** |
| સંભાળનાર | **Hypervisor** | **Container engine** (Docker) |
| અલગતા (Isolation) | **મજબૂત** | થોડી ઓછી |
| એક સર્વર પર | થોડાં | **ઘણાં** |

<svg viewBox="0 0 330 150" width="330" height="150" role="img" aria-label="વર્ચ્યુઅલ મશીનમાં દરેકનું ગેસ્ટ ઓએસ, કન્ટેનરમાં સહિયારું હોસ્ટ ઓએસ">
  <g stroke="#059669" fill="#d1fae5"><rect x="5" y="122" width="150" height="22"/><rect x="5" y="98" width="150" height="22"/><rect x="5" y="74" width="150" height="22"/><rect x="5" y="36" width="72" height="36"/><rect x="83" y="36" width="72" height="36"/><rect x="5" y="12" width="72" height="22"/><rect x="83" y="12" width="72" height="22"/></g>
  <g stroke="#059669" fill="#d1fae5"><rect x="175" y="122" width="150" height="22"/><rect x="175" y="98" width="150" height="22"/><rect x="175" y="74" width="150" height="22"/><rect x="175" y="50" width="46" height="22"/><rect x="227" y="50" width="46" height="22"/><rect x="279" y="50" width="46" height="22"/></g>
  <g font-size="10" fill="#065f46" text-anchor="middle"><text x="80" y="137">Hardware</text><text x="80" y="113">Host OS</text><text x="80" y="89">Hypervisor</text><text x="41" y="58">Guest OS</text><text x="119" y="58">Guest OS</text><text x="41" y="27">App A</text><text x="119" y="27">App B</text><text x="250" y="137">Hardware</text><text x="250" y="113">Host OS</text><text x="250" y="89">Docker Engine</text><text x="198" y="65">App A</text><text x="250" y="65">App B</text><text x="302" y="65">App C</text></g>
  <g font-size="11" fill="currentColor"><text x="200" y="30">Container (હળવું)</text></g>
</svg>

### 2. Docker ના શબ્દો

| શબ્દ | અર્થ | રસોઈ સાથે |
|---|---|---|
| **Dockerfile** | બનાવવાની સૂચના (લખાણ) | રેસિપી |
| **Image** | તૈયાર, **ન બદલાય** (read-only) નમૂનો | ફ્રોઝન પૅકેટ |
| **Container** | image નું **ચાલતું રૂપ** | ગરમ કરેલી વાનગી |
| **Registry** | image રાખવાની જગ્યા — **Docker Hub** | સુપરમાર્કેટ |
| **Volume** | કન્ટેનર કાઢો તો પણ **ડેટા રહે** | ફ્રિજ |
| **Network** | કન્ટેનર વચ્ચે જોડાણ | |
| **Docker Compose** | **ઘણાં** કન્ટેનર એક YAML થી | આખી થાળી |

- Image **સ્તરોમાં (Layers)** બને; ન બદલાયેલું સ્તર ફરી વપરાય (cache) → ઝડપી.

### 3. Dockerfile

```dockerfile
FROM php:8.3-apache  # પાયાની image
WORKDIR /var/www/html  # કામ કરવાનું ફોલ્ડર
COPY . .  # કોડ અંદર મૂકો
RUN docker-php-ext-install pdo_mysql  # build વખતે ચાલે
EXPOSE 80  # port ની જાણ
CMD ["apache2-foreground"]  # કન્ટેનર શરૂ થાય ત્યારે ચાલે
```
- **RUN = build વખતે; CMD = ચાલુ કરતી વખતે** (બદલી શકાય); **ENTRYPOINT** = હંમેશા ચાલે.
- **Multi-stage build** = પહેલા stage માં build, છેલ્લી image માં ફક્ત તૈયાર ફાઇલ → image **નાની અને સુરક્ષિત** (`FROM node AS build` … `COPY --from=build`).

### 4. આદેશ

| આદેશ | કામ |
|---|---|
| `docker build -t app .` | Dockerfile → image |
| `docker run -d -p 8080:80 app` | કન્ટેનર ચલાવો (**બહાર 8080 : અંદર 80**) |
| `docker ps` / `ps -a` | ચાલતાં / બધાં |
| `docker images` | image ની યાદી |
| `docker exec -it <id> bash` | અંદર જાઓ |
| `docker logs`, `stop`, `rm`, `rmi` | log, બંધ, કન્ટેનર કાઢો, image કાઢો |
| `docker pull` / `push` | registry માંથી / માં |
| `docker compose up -d` | બધી સેવા ચાલુ |

### 5. કેવી રીતે કામ કરે અને સુરક્ષા
- Linux ના **Namespaces** (કોણ શું **જુએ** — અલગતા) + **cgroups** (કેટલું CPU/મેમરી **વાપરે** — મર્યાદા).
- ધોરણ: **OCI (Open Container Initiative)**. બીજા: **Podman** (daemon વગર), **containerd**.
- ઘણાં કન્ટેનર સંભાળવા → **Kubernetes** (Orchestration).
- સુરક્ષા: નાની image (Alpine), **root તરીકે ન ચલાવો**, image scan (Trivy), પાસવર્ડ image માં **નહીં**.

## ટ્રિક
- **Dockerfile → (build) → Image → (run) → Container.** Class અને Object જેવું: **Image = Class, Container = Object**.
- `-p 8080:80` → "**બહાર : અંદર**".
- **Namespace = દીવાલ, cgroup = રેશન.**
- ડેટા સાચવવો હોય → **Volume** (નહીં તો કન્ટેનર સાથે જાય).

## ઉદાહરણ
**ઉદાહરણ 1:** VM કરતાં container ઝડપી શરૂ કેમ? → પૂરું OS boot નથી થતું; **Host kernel સહિયારો**

**ઉદાહરણ 2:** MySQL કન્ટેનર કાઢી નાખ્યું, ડેટા ગયો. ભૂલ? → **Volume** ન વાપર્યું

**ઉદાહરણ 3:** app + database + redis એક આદેશથી ચાલુ કરવાં. → **Docker Compose**

**ઉદાહરણ 4:** એક image માંથી કેટલાં container બને? → **ગમે તેટલાં**
