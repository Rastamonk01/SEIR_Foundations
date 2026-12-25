#These are   for  public

resource "aws_subnet" "public-eu-west-1a" {
  vpc_id                  = aws_vpc.run21.id
  cidr_block              = "10.202.1.0/24"
  availability_zone       = "eu-west-1a"
  map_public_ip_on_launch = true

  tags = {
    "Name"    = "public-eu-west-1a"
    "Service" = "application1"
    "Owner"   = "Luke"
    "Planet"  = "Mustafar"
  }
}

resource "aws_subnet" "public-eu-west-1b" {
  vpc_id                  = aws_vpc.run21.id
  cidr_block              = "10.202.2.0/24"
  availability_zone       = "eu-west-1b"
  map_public_ip_on_launch = true

  tags = {
    "Name"    = "public-eu-west-1b"
    "Service" = "application1"
    "Owner"   = "Luke"
    "Planet"  = "Mustafar"
  }
}


resource "aws_subnet" "public-eu-west-1c" {
  vpc_id                  = aws_vpc.run21.id
  cidr_block              = "10.202.3.0/24"
  availability_zone       = "eu-west-1c"
  map_public_ip_on_launch = true

  tags = {
    "Name"    = "public-eu-west-1c"
    "Service" = "application1"
    "Owner"   = "Luke"
    "Planet"  = "Mustafar"
  }
}

#these are for private
resource "aws_subnet" "private-eu-west-1a" {
  vpc_id            = aws_vpc.run21.id
  cidr_block        = "10.202.11.0/24"
  availability_zone = "eu-west-1a"

  tags = {
    "Name"    = "private-eu-west-1a"
    "Service" = "application1"
    "Owner"   = "Luke"
    "Planet"  = "Mustafar"
  }
}

resource "aws_subnet" "private-eu-west-1b" {
  vpc_id            = aws_vpc.run21.id
  cidr_block        = "10.202.12.0/24"
  availability_zone = "eu-west-1b"

  tags = {
    "Name"    = "private-eu-west-1b"
    "Service" = "application1"
    "Owner"   = "Luke"
    "Planet"  = "Mustafar"
  }
}


resource "aws_subnet" "private-eu-west-1c" {
  vpc_id            = aws_vpc.run21.id
  cidr_block        = "10.202.13.0/24"
  availability_zone = "eu-west-1c"

  tags = {
    "Name"    = "private-eu-west-1c"
    "Service" = "application1"
    "Owner"   = "Luke"
    "Planet"  = "Mustafar"
  }
}
