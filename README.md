<p align="center"><samp>ENGINEERING FIELD NOTES &nbsp;/&nbsp; SRI LANKA</samp></p>
<h1 align="center">Kavindu Umayanga</h1>
<p align="center"><strong>Aspiring Cloud &amp; DevOps Engineer</strong><br>Microsoft Senior Student Ambassador</p>
<p align="center"><img src="assets/terminal/boot.svg" width="452" alt="Kavindu's CloudOps shell checks the lab and runs whoami."></p>
<p align="center"><a href="https://www.linkedin.com/in/kavindu-umayanga/"><img src="assets/links/linkedin.svg" alt="Connect on LinkedIn"></a> &nbsp; <a href="https://github.com/kavinduumayanga"><img src="assets/links/github.svg" alt="Visit my GitHub profile"></a></p>

## `$ whoami`

In my Linux lab, I stopped one of two Tomcat servers and sent another request through Nginx. Seeing which server answered taught me more about failover than the architecture diagram alone.

I'm an undergraduate at **SLIIT in Sri Lanka**. I build small labs around questions like that one, from how to verify a service restart to how a commit reaches Azure. I share the steps in workshops so other students can try them too.

[Selected projects](#work) · [Credentials](#certifications) · [Community](#leadership)

<a name="work"></a>

## Selected projects

### Seven VMs, one request path

[**Multi-tier Linux Infrastructure Deployment ↗**](https://github.com/kavinduumayanga/devops-multi-tier-deployment)<br>
`Vagrant` · `VMware Fusion` · `Nginx` · `Tomcat` · `MySQL`

I configured seven Linux guests by hand and deployed the same Java WAR to two Tomcat instances. A dashboard identifies which instance served the request and checks the shared services. I used it to test round-robin routing, failover and recovery through Nginx.

**More from the lab**

- [**Linux Server Health Monitoring & Auto-Recovery**](https://github.com/kavinduumayanga/linux-server-health-monitor) · Bash, cron, systemd<br>
  Checks the host every minute, attempts to restart stopped Nginx or MySQL services, then logs whether each restart worked. A separate HTTP check tests what a visitor can reach.
- [**Azure Static Web Apps Deployment**](https://github.com/kavinduumayanga/azure-staticweb-demo) · Azure Static Web Apps, GitHub Actions<br>
  A Student Ambassadors demo with a checked-in workflow that deploys changes to `main` and closes the preview environment when a pull request closes.
- [**DevLaunch**](https://github.com/kavinduumayanga/github-actions-devdays-demo) · Node.js, Express, GitHub Actions, Azure App Service<br>
  For GitHub Dev Days, I wrote tests for the service's `/health` response and a workshop guide that takes participants from a local test run to setting up cloud deployment.
- [**CertLoop**](https://github.com/kavinduumayanga/certloop) · Python, FastAPI, SQLite, SMTP<br>
  Turns a participant CSV into individual PDF certificates. An operator confirms the batch before email goes out and can retry failed deliveries without resending the entire batch.
- [**TutorSphere · Azure Blob migration**](https://github.com/kavinduumayanga/tutorsphere-platform/blob/main/scripts/migrateUploadsToAzure.ts) · TypeScript, Azure Blob Storage, MongoDB<br>
  I wrote a migration tool for existing uploads. Its dry run lists planned uploads and record updates before any files move.

## Engineering toolbox

| Area | Tools and practice |
| --- | --- |
| **Cloud lab** | <img src="assets/icons/azure.png" width="22" height="22" alt="Azure"> Azure Static Web Apps and Blob Storage. Currently learning AWS infrastructure and <img src="assets/icons/docker.png" width="22" height="22" alt="Docker"> Docker. |
| **Linux** | <img src="assets/icons/linux.png" width="22" height="22" alt="Linux"> Linux service administration on <img src="assets/icons/ubuntu.svg" width="22" height="22" alt="Ubuntu"> Ubuntu and CentOS Stream. |
| **Automation** | <img src="assets/icons/git.svg" width="22" height="22" alt="Git"> Git and GitHub for changes, <img src="assets/icons/githubactions.png" width="22" height="22" alt="GitHub Actions"> GitHub Actions for delivery, Bash and <img src="assets/icons/python.svg" width="22" height="22" alt="Python"> Python for repeatable tasks. |
| **Lab network** | <img src="assets/icons/vagrant.svg" width="22" height="22" alt="Vagrant"> Vagrant and VMware Fusion for lab guests. <img src="assets/icons/nginx.svg" width="22" height="22" alt="Nginx"> Nginx routes traffic to Apache Tomcat. |
| **Shared services** | <img src="assets/icons/mysql.png" width="22" height="22" alt="MySQL"> MySQL for data, Memcached for cache, <img src="assets/icons/rabbitmq.svg" width="22" height="22" alt="RabbitMQ"> RabbitMQ for messaging and NFS for files. |
| **Java builds** | <img src="assets/icons/java.png" width="22" height="22" alt="Java"> Java and Maven for the lab's WAR. Spring Boot for [RideLink services](https://github.com/kavinduumayanga/ridelink-backend). |

**How I work**<br>
`PLAN` → `CODE` → `BUILD` → `TEST` → `RELEASE` → `DEPLOY` → `OPERATE` → `MONITOR`

A green service status tells me the process is running. An HTTP check tells me whether it serves a request. When those answers differ, I have a test case for the next release.

<a name="certifications"></a>

## Credentials

Each badge opens the individual credential issued through Microsoft Learn.

| Microsoft Azure | GitHub |
| :---: | :---: |
| [<img src="assets/certifications/AZ-104.png" width="72" height="72" alt="Verify Microsoft Certified Azure Administrator Associate">][az104]<br>**Azure Administrator Associate**<br>`AZ-104` | [<img src="assets/certifications/GH-200.png" width="72" height="72" alt="Verify GitHub Actions certification">][gh200]<br>**GitHub Actions**<br>`GH-200` |
| [<img src="assets/certifications/AZ-900.png" width="72" height="72" alt="Verify Microsoft Certified Azure Fundamentals">][az900]<br>**Azure Fundamentals**<br>`AZ-900` | [<img src="assets/certifications/GH-900.png" width="72" height="72" alt="Verify GitHub Foundations certification">][gh900]<br>**GitHub Foundations**<br>`GH-900` |

<a name="leadership"></a>

## Community

**15+ technical sessions** &nbsp;·&nbsp; **1,000+ attendees reached** &nbsp;·&nbsp; **4 professional certifications**

I'm a **Microsoft Senior Student Ambassador**, **Community Lead** at the Microsoft IT Pro Community Sri Lanka, and **Sub Lead, Marketing** at the MS Club of SLIIT.

As a speaker and workshop facilitator, I've walked students through build and deployment at **GitHub Dev Days Sri Lanka** and building a chatbot with Azure AI Foundry at **TechXplore 2.0**. For **Global Azure Bootcamp Sri Lanka** in Colombo, my contribution was to the registration site attendees used to confirm their places.

### Open-source contributions

| Contribution | What I contributed |
| --- | --- |
| **Bug report** · [HashiCorp #185](https://github.com/hashicorp/vagrant-vmware-desktop/issues/185) | Traced a Vagrant timeout on Apple Silicon to VMware network verification. Shared the environment, debug output and a minimal Vagrantfile with the maintainers. |
| **Merged PR** · [Bootcamp #41](https://github.com/dinethsiriwardana/global-az-bootcamp-colombo-website-react/pull/41) | Connected the attendance page to the confirmation API. A second click on a valid link now shows that the attendee is already confirmed. |

## GitHub activity

**149 contributions** on my public GitHub calendar from June through November 2026.

<img src="assets/activity/jun-nov-2026.svg" width="400" alt="Monthly contributions in 2026. June 22, July 14, August 5, September 42, October 54 and November 12.">

[Live contribution history](https://github.com/kavinduumayanga#js-contribution-activity) · [Latest generated calendar](https://github.com/kavinduumayanga/kavinduumayanga/tree/output) · [Play the archived contribution snake](assets/animations/contributions.gif)

---

`kavindu@cloudops:~$ echo "Always learning. Always building."`

I'm open to **Cloud & DevOps opportunities**, technical collaboration and sharing what I've learned. [Connect on LinkedIn](https://www.linkedin.com/in/kavindu-umayanga/) or [find me on GitHub](https://github.com/kavinduumayanga).

[az104]: https://learn.microsoft.com/en-us/users/kavinduumayanga-3537/credentials/23031adf6fd06e8a
[az900]: https://learn.microsoft.com/en-us/users/kavinduumayanga-3537/credentials/19c1d799945f4da9
[gh200]: https://learn.microsoft.com/en-us/users/kavinduumayanga-3537/credentials/a0f487c27bc46143
[gh900]: https://learn.microsoft.com/en-us/users/kavinduumayanga-3537/credentials/6540d375e30bdf23
