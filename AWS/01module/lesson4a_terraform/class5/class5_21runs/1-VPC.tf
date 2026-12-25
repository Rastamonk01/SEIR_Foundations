# this  makes  vpc.id which is aws_vpc.run21.id
resource "aws_vpc" "run21" {
  cidr_block = "10.202.0.0/16"

  tags = {
    "Name"    = "run21"
    "Service" = "application1"
    "Owner"   = "Chewbacca"
    "Planet"  = "Mustafar"
  }
}
