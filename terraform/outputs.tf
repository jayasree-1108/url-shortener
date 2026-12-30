output "ec2_public_ip" {
  value = aws_instance.devops_server.public_ip
}

output "ecr_repository_url" {
  value = aws_ecr_repository.url_shortener.repository_url
}

output "ssh_command" {
  value = "ssh -i ~/.ssh/${var.key_name}.pem ubuntu@${aws_instance.devops_server.public_ip}"
}
