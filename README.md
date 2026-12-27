# College Notice Board
Students read notices; the admin posts them with PDF attachments.
Flask, MySQL (RDS), S3, EC2 behind a load balancer with Auto Scaling.

## Run locally
    pip install -r requirements.txt
    ADMIN_PASSWORD=test123 python app.py
Open http://localhost:8000

## Deploy on AWS (us-east-1)
1. Security groups: alb-sg (HTTP 80 from anywhere), app-sg (TCP 8000 from alb-sg),
   db-sg (MySQL 3306 from app-sg).
2. S3: create a bucket, keep "Block all public access" on.
3. RDS: MySQL, db.t3.micro or db.t4g.micro, single AZ, user `admin`, initial database
   name `noticeboard`, public access off, group db-sg.
4. Launch template: Ubuntu 24.04, t3.micro, group app-sg, an instance profile that
   allows S3, and user-data.sh with your values.
5. Target group: instances, HTTP 8000, health check /health.
6. Load balancer: application, internet-facing, 2 subnets, alb-sg, listener 80 to the target group.
7. Auto Scaling group: the launch template, 2 subnets, attach the target group,
   min 1, desired 1, max 2, target tracking on average CPU at 40%.

## Demo
Open the load balancer DNS name with http://, post a notice with a PDF, then run:

    ab -t 600 -n 100000 -c 20 http://LOAD-BALANCER-DNS/load

Watch EC2 > Auto Scaling group > Activity. A second server takes several minutes.

## Clean up
Delete the Auto Scaling group, load balancer, target group, RDS database and S3 bucket.
