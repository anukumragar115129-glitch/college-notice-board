::: {align="center"}
# ☁️ SRM College Notice Board on AWS

### A scalable, cloud-hosted notice board for college announcements

```{=html}
<p>
```
`<img src="https://img.shields.io/badge/AWS-Cloud%20Deployment-FF9900?style=for-the-badge&logo=amazonaws&logoColor=white" alt="AWS">`{=html}
`<img src="https://img.shields.io/badge/EC2-Compute-232F3E?style=for-the-badge&logo=amazonec2&logoColor=white" alt="EC2">`{=html}
`<img src="https://img.shields.io/badge/S3-File%20Storage-569A31?style=for-the-badge&logo=amazons3&logoColor=white" alt="S3">`{=html}
`<img src="https://img.shields.io/badge/Load%20Balancer-High%20Availability-7B42BC?style=for-the-badge" alt="Load Balancer">`{=html}
```{=html}
</p>
```
**A hands-on AWS project demonstrating deployment, load balancing,
scaling, storage, monitoring, and performance testing.**
:::

------------------------------------------------------------------------

```{=html}
<table>
```
```{=html}
<tr>
```
```{=html}
<td width="50%" valign="top">
```
### 🎯 Project goal

Provide a central web page where students can view college notices and
open attached PDF documents.

```{=html}
</td>
```
```{=html}
<td width="50%" valign="top">
```
### 🧰 Cloud environment

**AWS Region:** US East (N. Virginia) --- `us-east-1`\
**Application server:** Gunicorn\
**Target group protocol:** HTTP on port `8000`

```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
</table>
```
## 🌟 Project overview

The **SRM College Notice Board** is a web application deployed on Amazon
Web Services. It displays announcements with a title, description,
publication date, and downloadable PDF attachment. The AWS deployment
places the application behind an internet-facing Application Load
Balancer (ALB), with EC2 instances registered in a target group.

Amazon S3 is used to store notice attachments. EC2 Auto Scaling and
Amazon CloudWatch provide the foundation for scaling and monitoring the
application.

> **Demo note:** The screenshots show a sample "Mid Semester Exam"
> notice and a sample exam schedule PDF. The PDF itself is labelled as a
> demonstration document, not an official exam schedule.

## ✨ Features

  -----------------------------------------------------------------------
  Feature                             Description
  ----------------------------------- -----------------------------------
  📢 Notice board                     Displays college announcements and
                                      notice details

  📄 PDF attachments                  Provides links to downloadable
                                      notice documents

  🪣 Amazon S3                        Stores PDF notice files as S3
                                      objects

  ⚖️ Application Load Balancer        Routes incoming HTTP traffic to
                                      registered targets

  🖥️ Amazon EC2                       Runs the application on EC2
                                      instances

  📈 Auto Scaling                     Adjusts the number of application
                                      instances based on scaling policy

  📊 Amazon CloudWatch                Provides CPU utilization metrics
                                      for monitoring

  🧪 ApacheBench                      Generates HTTP traffic for a basic
                                      performance test

  🗄️ Amazon RDS for MySQL             Database resource provisioned for
                                      the project; application
                                      connectivity still needs validation
  -----------------------------------------------------------------------

## 🏗️ AWS architecture

``` mermaid
flowchart TD
    A[Students / Visitors] --> B[Internet-facing Application Load Balancer]
    B --> C[EC2 Target Group - HTTP : 8000]
    C --> D[EC2 Application Instance 1]
    C --> E[EC2 Application Instance 2]
    F[EC2 Auto Scaling Group] -. manages capacity .-> D
    F -. manages capacity .-> E
    D --> G[Notice Board Application - Gunicorn]
    E --> G
    G --> H[Amazon S3 - PDF Notice Files]
    I[Amazon CloudWatch] -. monitors CPU .-> D
    I -. monitors CPU .-> E
    I -. scaling signals .-> F
    G -. database integration to verify .-> J[Amazon RDS for MySQL]
```

### 🔄 Request flow

1.  A student or visitor opens the public ALB endpoint.
2.  The ALB forwards the HTTP request to the EC2 target group on port
    `8000`.
3.  A healthy EC2 instance handles the request and serves the notice
    board.
4.  The notice page provides a link to the PDF stored in Amazon S3.
5.  CloudWatch collects monitoring metrics, which can be used by the
    Auto Scaling policy.

## 🧩 AWS services used

```{=html}
<table>
```
```{=html}
<thead>
```
```{=html}
<tr>
```
```{=html}
<th>
```
Service / Tool
```{=html}
</th>
```
```{=html}
<th>
```
Role in the project
```{=html}
</th>
```
```{=html}
</tr>
```
```{=html}
</thead>
```
```{=html}
<tbody>
```
```{=html}
<tr>
```
```{=html}
<td>
```
`<b>`{=html}Amazon EC2`</b>`{=html}
```{=html}
</td>
```
```{=html}
<td>
```
Hosts the web application instances.
```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td>
```
`<b>`{=html}Application Load Balancer`</b>`{=html}
```{=html}
</td>
```
```{=html}
<td>
```
Distributes incoming requests across registered targets.
```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td>
```
`<b>`{=html}EC2 Target Group`</b>`{=html}
```{=html}
</td>
```
```{=html}
<td>
```
Registers instances and performs health checks.
```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td>
```
`<b>`{=html}EC2 Auto Scaling`</b>`{=html}
```{=html}
</td>
```
```{=html}
<td>
```
Adjusts application capacity according to the configured scaling policy.
```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td>
```
`<b>`{=html}Amazon CloudWatch`</b>`{=html}
```{=html}
</td>
```
```{=html}
<td>
```
Displays CPU utilization and supports scaling alarms.
```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td>
```
`<b>`{=html}Amazon S3`</b>`{=html}
```{=html}
</td>
```
```{=html}
<td>
```
Stores downloadable PDF notice files.
```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td>
```
`<b>`{=html}Amazon RDS for MySQL`</b>`{=html}
```{=html}
</td>
```
```{=html}
<td>
```
Provides a managed relational database resource.
```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td>
```
`<b>`{=html}AWS IAM`</b>`{=html}
```{=html}
</td>
```
```{=html}
<td>
```
Provides identity and role-based permissions for AWS resources.
```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td>
```
`<b>`{=html}ApacheBench (ab)`</b>`{=html}
```{=html}
</td>
```
```{=html}
<td>
```
Runs an HTTP load test and reports response statistics.
```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td>
```
`<b>`{=html}Gunicorn`</b>`{=html}
```{=html}
</td>
```
```{=html}
<td>
```
Application server identified in the benchmark output.
```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
</tbody>
```
```{=html}
</table>
```
## 📸 Deployment evidence

Add the corresponding **sanitized** screenshots to `docs/screenshots/`.
The paths below are suggested filenames; rename your images or update
the links to match your repository.

```{=html}
<table>
```
```{=html}
<tr>
```
```{=html}
<td width="50%" valign="top">
```
### 🌐 Application interface

![Notice board UI](docs/screenshots/notice-board-ui.png)

*Notice board page showing the sample announcement and PDF link.*

```{=html}
</td>
```
```{=html}
<td width="50%" valign="top">
```
### 🪣 PDF in Amazon S3

![S3 PDF object](docs/screenshots/pdf-notice-s3.png)

*PDF notice object stored in the S3 bucket.*

```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td width="50%" valign="top">
```
### 📄 PDF preview

![PDF preview](docs/screenshots/pdf-preview.png)

*Sample exam schedule PDF opened in the browser.*

```{=html}
</td>
```
```{=html}
<td width="50%" valign="top">
```
### ⚖️ Application Load Balancer

![ALB overview](docs/screenshots/alb-overview.png)

*Internet-facing ALB shown in Active state.*

```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td width="50%" valign="top">
```
### 💚 Target group health

![Target group](docs/screenshots/target-group-health.png)

*Two registered targets shown as healthy.*

```{=html}
</td>
```
```{=html}
<td width="50%" valign="top">
```
### 🖥️ EC2 instances

![EC2 instances](docs/screenshots/ec2-instances.png)

*Two running `t3.micro` instances with status checks passed.*

```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td width="50%" valign="top">
```
### 📈 Auto Scaling activity

![Auto Scaling activity](docs/screenshots/autoscaling-activity.png)

*Scaling activity showing capacity increasing from one to two
instances.*

```{=html}
</td>
```
```{=html}
<td width="50%" valign="top">
```
### 📊 CloudWatch CPU metrics

![CloudWatch CPU](docs/screenshots/cloudwatch-cpu.png)

*CPU utilization during the load-test window.*

```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
<tr>
```
```{=html}
<td width="50%" valign="top">
```
### 🧪 ApacheBench results

![ApacheBench results](docs/screenshots/apachebench-results.png)

*HTTP benchmark output captured from the terminal.*

```{=html}
</td>
```
```{=html}
<td width="50%" valign="top">
```
### 🗄️ RDS and IAM configuration

![RDS MySQL](docs/screenshots/rds-mysql.png)

*RDS resource and IAM configuration evidence. Use separate screenshots
if available.*

```{=html}
</td>
```
```{=html}
</tr>
```
```{=html}
</table>
```
## 🧪 Performance testing

ApacheBench was used to generate HTTP traffic against the load balancer.

### Command used

``` bash
ab -r -t 900 -n 1000000 -c 20 http://<ALB-DNS-NAME>/load
```

Replace `<ALB-DNS-NAME>` with your own ALB DNS name when running the
test. Do not publish private endpoints or credentials in this README.

### Captured results

  Metric                                                        Result
  -------------------------------------------------- -----------------
  Test duration                                        888.185 seconds
  Concurrency level                                                 20
  Complete requests                                             16,957
  Failed requests                                                2,312
  Mean requests per second                                       19.09
  Mean time per request                                   1,047.574 ms
  Mean time per request across concurrent requests           52.379 ms
  Transfer rate                                              3.38 KB/s
  50th percentile response time                                 896 ms
  90th percentile response time                               1,271 ms
  95th percentile response time                               1,829 ms
  99th percentile response time                               2,755 ms
  Longest recorded request                                   36,859 ms

```{=html}
<blockquote>
```
`<b>`{=html}⚠️ Performance-test interpretation`</b>`{=html}`<br>`{=html}
The captured run completed 16,957 requests and reported 2,312 failed
requests. ApacheBench identified these as response-length failures; the
output showed zero connection, receive, or exception failures. The
command had a 900-second time limit and a one-million-request upper
bound, but the captured run ended after approximately 888 seconds.
Therefore, this should be described as an initial load-test run---not as
a successful one-million-request test.
```{=html}
</blockquote>
```
### Recommended follow-up

-   Check why the `/load` endpoint returns responses with inconsistent
    lengths.
-   Confirm that the endpoint returns a stable response for every
    request.
-   Repeat the benchmark after fixing the response issue.
-   Compare benchmark results with ALB target health and CloudWatch
    metrics.

## ✅ Deployment validation

  -----------------------------------------------------------------------
  Check                               Evidence / status
  ----------------------------------- -----------------------------------
  Notice board page displayed         ✅ Demonstrated

  Sample notice and PDF link          ✅ Demonstrated
  displayed                           

  PDF object visible in S3            ✅ Demonstrated

  Application Load Balancer active    ✅ Demonstrated

  Two healthy target-group targets    ✅ Demonstrated

  Two running EC2 `t3.micro`          ✅ Demonstrated
  instances                           

  EC2 status checks passed            ✅ Demonstrated

  Auto Scaling activity from one to   ✅ Demonstrated
  two instances                       

  CloudWatch CPU metrics captured     ✅ Demonstrated

  ApacheBench test executed           ✅ Demonstrated

  RDS MySQL resource shown as         ✅ Resource provisioned
  Available                           

  Application-to-RDS connection and   ⏳ Not yet verified
  CRUD operations                     

  ApacheBench response-length         ⏳ Requires investigation
  failures resolved                   

  HTTPS and final security review     ⏳ Recommended
  -----------------------------------------------------------------------

## 🔐 Security and deployment recommendations

Before publishing this project on GitHub:

-   **Remove sensitive details** from screenshots, including AWS account
    IDs, student email addresses, access keys, tokens, and private
    endpoints.
-   Never commit AWS credentials, database passwords, `.env` files, or
    private configuration.
-   Use an EC2 IAM role with least-privilege S3 permissions instead of
    hard-coded credentials.
-   Keep the database in a private subnet and allow database access only
    from the application security group.
-   Use HTTPS with a valid TLS certificate for a public-facing
    deployment.
-   Review S3 bucket and object permissions; do not make the entire
    bucket public just to serve PDF downloads.
-   Stop or delete unused EC2, ALB, NAT Gateway, and RDS resources after
    a lab/demo to avoid unexpected AWS charges.

## 🚀 Future improvements

-   [ ] Add administrator authentication and authorization.
-   [ ] Connect the application to RDS and verify create, read, update,
    and delete operations.
-   [ ] Add search, filtering, and categories for notices.
-   [ ] Add notice expiry and archive functionality.
-   [ ] Configure HTTPS and a custom domain.
-   [ ] Add CloudWatch alarms and notifications.
-   [ ] Improve the load-test endpoint and repeat performance testing.
-   [ ] Add automated deployment using a CI/CD pipeline.

## 📚 Key learning outcomes

Through this project, I gained practical experience in:

-   Deploying a web application on AWS EC2.
-   Configuring an Application Load Balancer and target-group health
    checks.
-   Understanding Auto Scaling and CPU-based scaling activity.
-   Storing downloadable files in Amazon S3.
-   Monitoring compute resources with CloudWatch.
-   Running and interpreting HTTP load tests with ApacheBench.
-   Applying IAM roles and basic cloud security practices.
-   Understanding how multiple AWS services work together in a cloud
    deployment.

## 📁 Suggested repository structure

``` text
college-notice-board/
├── README.md
├── app/
├── docs/
│   └── screenshots/
│       ├── notice-board-ui.png
│       ├── pdf-notice-s3.png
│       ├── pdf-preview.png
│       ├── alb-overview.png
│       ├── target-group-health.png
│       ├── ec2-instances.png
│       ├── autoscaling-activity.png
│       ├── cloudwatch-cpu.png
│       ├── apachebench-results.png
│       └── rds-mysql.png
├── deployment/
├── requirements.txt
└── .gitignore
```

Adjust this structure to match the actual files in your repository. Do
not create empty folders just to match this example.

------------------------------------------------------------------------

::: {align="center"}
### 👨‍💻 Project by Anurag Kumar

**Cloud Computing \| AWS Deployment Project**

*Built as a practical demonstration of deploying and monitoring a
cloud-hosted college notice board.*
:::
