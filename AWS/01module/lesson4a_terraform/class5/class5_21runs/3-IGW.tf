resource "aws_internet_gateway" "igw" {
  vpc_id = aws_vpc.run21.id

  tags = {
    "Name"    = "run21_IG"
    "Service" = "application1"
    "Owner"   = "Luke"
    "Planet"  = "Mustafar"
  }
}
