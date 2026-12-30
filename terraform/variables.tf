variable "aws_region" {
  description = "AWS region to deploy resources"
  default     = "ap-south-1"
}

variable "instance_type" {
  description = "EC2 instance type (t3.medium = 2 vCPU, 4 GB RAM)"
  default     = "t3.medium"
}

variable "key_name" {
  description = "Name of your existing AWS EC2 key pair for SSH"
  type        = string
}

variable "my_ip" {
  description = "Your public IP in CIDR format (e.g. 103.x.x.x/32)"
  type        = string
}
