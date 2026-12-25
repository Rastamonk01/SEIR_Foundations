resource "aws_eip" "nat" {
  #vpc = true
  # depricated due to version 4.0 of the AWS provider

  tags = {
    "Name" = "nat"
  }
}

resource "aws_nat_gateway" "nat" {
  allocation_id = aws_eip.nat.id
  subnet_id     = aws_subnet.public-eu-west-1a.id

  tags = {
    "Name" = "nat"
  }

  depends_on = [aws_internet_gateway.igw]
}
