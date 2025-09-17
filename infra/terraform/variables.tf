variable "project_name" { type = string }
variable "aws_region" { type = string  default = "us-east-1" }
variable "instance_type" { type = string  default = "t3.large" }
variable "create_eip" { type = bool default = true }
variable "vpc_id" { type = string  default = null }
variable "public_subnet_id" { type = string  default = null }
variable "allow_ssh_cidr" { type = string  default = "0.0.0.0/0" }
variable "domain_zone_id" { type = string  default = null }
variable "oi_host" { type = string }
variable "n8n_host" { type = string }
variable "key_name" { type = string  default = null }

