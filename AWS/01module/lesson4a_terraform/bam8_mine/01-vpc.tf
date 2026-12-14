resource "aws_vpc" "mine" {
  cidr_block = "10.182.0.0/16"

  tags = {
    Name = "BAM8_mine"
  }
}