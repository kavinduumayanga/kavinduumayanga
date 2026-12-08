<h1 align="center">Kavindu Umayanga</h1>
<p align="center"><strong>Aspiring Cloud &amp; DevOps Engineer</strong><br>Microsoft Senior Student Ambassador</p>
<p align="center">Automate everything. Build resilient infrastructure. Deploy with confidence.</p>
<p align="center"><a href="https://www.linkedin.com/in/kavindu-umayanga/">LinkedIn</a> · <a href="https://github.com/kavinduumayanga">GitHub</a> · <a href="#featured-projects">Engineering projects</a></p>

## `$ whoami`

In my seven-VM Linux lab, I stopped one Tomcat server and watched where Nginx sent the next request. Experiments like that shape what I build. I want to understand how a service fails, what I can learn from its logs, and which recovery steps I can safely automate.

```yaml
name: Kavindu Umayanga
location: Sri Lanka
education: SLIIT undergrad
role: >-
  Aspiring Cloud &
  DevOps Engineer
community:
  - Student Ambassador
  - IT Pro Community lead
interests:
  - Linux reliability
  - Infra automation
  - Cloud delivery & CI/CD
learning: [AWS, Docker]
```

## `$ ls ./toolbox`

### <img src="assets/icons/azure.png" width="24" height="24" alt="Microsoft Azure logo"> Cloud platforms

**Microsoft Azure** for deployment labs and workshops. Currently learning **Amazon Web Services (AWS)**.

### <img src="assets/icons/linux.png" width="24" height="24" alt="Linux logo"> Operating systems & infrastructure

Linux guests running **Ubuntu** and **CentOS Stream**, managed with **Vagrant** on **VMware Fusion**. I use **Nginx** to balance requests across **Apache Tomcat** servers.

### <img src="assets/icons/githubactions.png" width="24" height="24" alt="GitHub Actions logo"> DevOps & automation

**Git** and **GitHub** for version control, **GitHub Actions** for CI/CD, **Bash** for service checks, and **Python** for batch jobs.

### <img src="assets/icons/docker.png" width="24" height="24" alt="Docker logo"> Containers

Currently learning **Docker**, with a focus on how an image becomes a running container.

### <img src="assets/icons/mysql.png" width="24" height="24" alt="MySQL logo"> Databases & infrastructure services

**MySQL** for shared data, **Memcached** for caching, **RabbitMQ** for messaging, and **NFS** for shared files.

### <img src="assets/icons/java.png" width="24" height="24" alt="Java logo"> Supporting technologies

**Java** and **Maven** for the lab's deployable WAR. I also use **Spring Boot** in my [RideLink coursework](https://github.com/kavinduumayanga/ridelink-backend).

## `$ cat certifications`

| Badge | Verified credential |
| :---: | --- |
| <img src="assets/certifications/AZ-104.png" width="48" height="48" alt="Microsoft Certified Associate badge"> | [**AZ-104** · Microsoft Certified: Azure Administrator Associate](https://learn.microsoft.com/en-us/users/kavinduumayanga-3537/credentials/23031adf6fd06e8a) |
| <img src="assets/certifications/AZ-900.png" width="48" height="48" alt="Microsoft Certified Fundamentals badge"> | [**AZ-900** · Microsoft Certified: Azure Fundamentals](https://learn.microsoft.com/en-us/users/kavinduumayanga-3537/credentials/19c1d799945f4da9) |
| <img src="assets/certifications/GH-200.png" width="48" height="48" alt="GitHub Actions badge"> | [**GH-200** · GitHub Actions](https://learn.microsoft.com/en-us/users/kavinduumayanga-3537/credentials/a0f487c27bc46143) |
| <img src="assets/certifications/GH-900.png" width="48" height="48" alt="GitHub Foundations badge"> | [**GH-900** · GitHub Foundations](https://learn.microsoft.com/en-us/users/kavinduumayanga-3537/credentials/6540d375e30bdf23) |

<a name="featured-projects"></a>

## `$ ls ./featured-projects`

### [Multi-tier Linux Infrastructure Deployment](https://github.com/kavinduumayanga/devops-multi-tier-deployment)

I configured seven Linux VMs with Vagrant and VMware Fusion. Nginx routes traffic to two Tomcat servers backed by MySQL, Memcached and NFS. A Java dashboard reports service health, including RabbitMQ. I tested Tomcat failover and documented recovery through the load balancer.

### [Linux Server Health Monitoring & Auto-Recovery](https://github.com/kavinduumayanga/linux-server-health-monitor)

A Bash script checks CPU, memory, disk, network connectivity and website availability every minute through cron. If Nginx or MySQL stops, it attempts a restart, checks whether the service came back, and writes the outcome to a persistent log.

### [Azure Static Web Apps Deployment](https://github.com/kavinduumayanga/azure-staticweb-demo)

I built this Student Ambassadors demo so learners could follow a change from a Git commit to a deployed site. The repository includes the GitHub Actions workflow that builds and deploys the HTML, CSS and JavaScript site to Azure Static Web Apps.

### [CertLoop](https://github.com/kavinduumayanga/certloop)

I built CertLoop to turn a participant CSV into personalized PDF certificates. The Python and FastAPI application waits for an operator to confirm the email batch, records each delivery attempt, and lets the operator retry failed sends without repeating the whole batch.

### [DevLaunch · GitHub Actions workshop](https://github.com/kavinduumayanga/github-actions-devdays-demo)

For GitHub Dev Days Sri Lanka, I prepared a Node.js and Express service with automated tests for its `/health` endpoint. The workshop walks participants through connecting GitHub Actions to Azure App Service and checking the deployed application.

## `$ ./devops-lifecycle.sh`

**PLAN → CODE → BUILD → TEST → RELEASE → DEPLOY → OPERATE → MONITOR**

↳ **Back to Plan.** If a restart appears successful but the website still fails its HTTP check, that observation gives me a test case for the next change.

## `$ git log --community`

- **August 2026 – present** · Microsoft Senior Student Ambassador
- **May 2026 – present** · Community Lead, Microsoft IT Pro Community Sri Lanka
- **February 2026 – present** · Sub Lead, Marketing, MS Club of SLIIT
- **May 2025 – August 2026** · Associate Microsoft Student Ambassador

At **TechXplore 2.0**, I spoke about building AI chatbots with Azure AI Foundry. At **GitHub Dev Days Sri Lanka**, I shared the build, test and deploy workflow. For **Global Azure Bootcamp Colombo**, I helped the event team manage attendance confirmations through the registration website.

## `$ cat community-impact`

| Community work | Owner-reported total |
| --- | ---: |
| Technical sessions | **15+** |
| Attendees reached | **1,000+** |
| Microsoft and GitHub certifications | **4** |

## `$ git log --open-source`

**[HashiCorp Vagrant VMware Desktop · bug report #185](https://github.com/hashicorp/vagrant-vmware-desktop/issues/185)**

Vagrant timed out while verifying VMware networking on my Apple Silicon Mac. I followed the debug log to the `Net::ReadTimeout` and documented the environment, reproduction steps and a minimal Vagrantfile for maintainers.

**[Global Azure Bootcamp Colombo · merged pull request #41](https://github.com/dinethsiriwardana/global-az-bootcamp-colombo-website-react/pull/41)**

I connected the attendance confirmation page to the event API. Opening a valid link a second time now tells the attendee that their place is already confirmed.

## `$ ./github-activity.sh`

In the 365 days through **8 December 2026 (UTC)**, GitHub recorded **1,085 contributions** on my profile. My longest streak in that window was **14 days**. Across **19** public repositories I own, excluding forks, the leading languages by code size were **TypeScript, Java, Python and HTML**.

[Live contribution history](https://github.com/kavinduumayanga#js-contribution-activity) · [Public repositories](https://github.com/kavinduumayanga?tab=repositories) · [Daily contribution snake](https://github.com/kavinduumayanga/kavinduumayanga/tree/output)

<details>
<summary>Play the contribution snake from 8 December 2026</summary>

![Animated snake tracing the squares on Kavindu's GitHub contribution calendar](assets/animations/contributions.gif)

</details>

---

`$ echo "Always learning. Always building."`

Open to Cloud & DevOps opportunities, technical collaborations, and knowledge sharing.

[LinkedIn](https://www.linkedin.com/in/kavindu-umayanga/) · [GitHub](https://github.com/kavinduumayanga)

`kavindu@cloudops:~$ █`
