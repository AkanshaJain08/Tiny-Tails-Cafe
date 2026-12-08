-- MySQL dump 10.13  Distrib 8.0.43, for Win64 (x86_64)
--
-- Host: localhost    Database: tinytailscafe_db
-- ------------------------------------------------------
-- Server version	8.0.43

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `accessory_section`
--

DROP TABLE IF EXISTS `accessory_section`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `accessory_section` (
  `accessory_name` varchar(35) NOT NULL,
  `color` varchar(30) DEFAULT NULL,
  `price` int DEFAULT NULL,
  PRIMARY KEY (`accessory_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `accessory_section`
--

LOCK TABLES `accessory_section` WRITE;
/*!40000 ALTER TABLE `accessory_section` DISABLE KEYS */;
INSERT INTO `accessory_section` VALUES ('bow','potla dots pink',670),('Headband','Emerald green with beads',560),('Swag Chain','Golden',890);
/*!40000 ALTER TABLE `accessory_section` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `adopter_details`
--

DROP TABLE IF EXISTS `adopter_details`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `adopter_details` (
  `name` varchar(30) DEFAULT NULL,
  `age` int DEFAULT NULL,
  `gender` char(6) DEFAULT NULL,
  `occupation` varchar(30) DEFAULT NULL,
  `phno` char(10) DEFAULT NULL,
  `email_id` varchar(30) DEFAULT NULL,
  `address` varchar(30) DEFAULT NULL,
  `type_of_residence` varchar(10) DEFAULT NULL,
  `landlord_permission` varchar(4) DEFAULT NULL,
  `total_family_members` int DEFAULT NULL,
  `family_approval` varchar(4) DEFAULT NULL,
  `existing_pets_number` int DEFAULT NULL,
  `current_pets_vaccination_status` varchar(4) DEFAULT NULL,
  `vet_contact_details` varchar(40) DEFAULT NULL,
  `reason_of_adoption` varchar(100) DEFAULT NULL,
  `financially_capable` char(3) DEFAULT NULL,
  `agreement` varchar(3) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `adopter_details`
--

LOCK TABLES `adopter_details` WRITE;
/*!40000 ALTER TABLE `adopter_details` DISABLE KEYS */;
INSERT INTO `adopter_details` VALUES ('Akansha',8,'F','Student','5678976578','dfgdyst@gmail.com','meerut','owned','null',2,'yes',0,'null','null','loneliness','yes','yes'),('Akansha',45,'F','Student','5677654545','akansha@gmail.com','ook lane','owned','null',2,'yes',0,'null','null','loneliness','yes','yes'),('Arif',67,'M','Bussiness','5677564457','asif@yahoo.com','ook lane','rented','yes',8,'yes',0,'null','null','lonely','yes','yes');
/*!40000 ALTER TABLE `adopter_details` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `authdet`
--

DROP TABLE IF EXISTS `authdet`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `authdet` (
  `Name` varchar(30) DEFAULT NULL,
  `Password` char(5) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `authdet`
--

LOCK TABLES `authdet` WRITE;
/*!40000 ALTER TABLE `authdet` DISABLE KEYS */;
INSERT INTO `authdet` VALUES ('Stella','08765');
/*!40000 ALTER TABLE `authdet` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `birthday_greetings`
--

DROP TABLE IF EXISTS `birthday_greetings`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `birthday_greetings` (
  `bday_greeting` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `birthday_greetings`
--

LOCK TABLES `birthday_greetings` WRITE;
/*!40000 ALTER TABLE `birthday_greetings` DISABLE KEYS */;
INSERT INTO `birthday_greetings` VALUES ('Happy {age}th birthday , {name}'),('Big woofs for your {age}th birthday, {name}'),('Cheers to {age} pawsome years , {name}'),('{name} turns {age} today - zoomies guaranteed'),('Happy {age} birthday , little fluffball {name}');
/*!40000 ALTER TABLE `birthday_greetings` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `cloth_section`
--

DROP TABLE IF EXISTS `cloth_section`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cloth_section` (
  `cloth_name` varchar(30) NOT NULL,
  `color` varchar(30) DEFAULT NULL,
  `price` int DEFAULT NULL,
  PRIMARY KEY (`cloth_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cloth_section`
--

LOCK TABLES `cloth_section` WRITE;
/*!40000 ALTER TABLE `cloth_section` DISABLE KEYS */;
INSERT INTO `cloth_section` VALUES ('Coat','Muted saga green',3400),('Raincoat','Salmon',7890),('shirt','sea green',1000);
/*!40000 ALTER TABLE `cloth_section` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `customer_details`
--

DROP TABLE IF EXISTS `customer_details`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `customer_details` (
  `Name` varchar(30) DEFAULT NULL,
  `age` int DEFAULT NULL,
  `gender` char(6) DEFAULT NULL,
  `phno` char(10) DEFAULT NULL,
  `pet_parent` char(3) DEFAULT NULL,
  `pet_name` varchar(30) DEFAULT NULL,
  `breed` varchar(30) DEFAULT NULL,
  `last_purchase_amount` int DEFAULT NULL,
  `cust_ID` char(5) NOT NULL,
  PRIMARY KEY (`cust_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `customer_details`
--

LOCK TABLES `customer_details` WRITE;
/*!40000 ALTER TABLE `customer_details` DISABLE KEYS */;
INSERT INTO `customer_details` VALUES ('Divya',34,'Female','6458758585','no','null','null',7890,'12212'),('Arry',33,'Male','3456654323','No',NULL,NULL,200,'12332'),('Maya',22,'Female','2345678900','Yes','Bustu','Doberman',1400,'23443'),('Maddy',45,'Male','3456786448','No','null','null',4560,'45876'),('Anushey',45,'Female','4567809567','Yes','Browny','Indie',5670,'56787');
/*!40000 ALTER TABLE `customer_details` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `dog_details`
--

DROP TABLE IF EXISTS `dog_details`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `dog_details` (
  `name` varchar(30) DEFAULT NULL,
  `age` int DEFAULT NULL,
  `gender` char(6) DEFAULT NULL,
  `breed` varchar(40) DEFAULT NULL,
  `color` varchar(20) DEFAULT NULL,
  `vaccination_status` char(3) DEFAULT NULL,
  `adoption_status` char(3) DEFAULT NULL,
  `dog_ID` char(5) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `dog_details`
--

LOCK TABLES `dog_details` WRITE;
/*!40000 ALTER TABLE `dog_details` DISABLE KEYS */;
INSERT INTO `dog_details` VALUES ('Buddy',4,'Male','GSD','Black-Brown','Yes','Yes','78987'),('Danny',5,'Male','Labrador','White','Yes','No','67878'),('Kali',7,'Female','Indie','Black','Yes','No','45678'),('Changu',6,'Male','Tibetan mastiff','Brown','No','No','45600'),('Mangu',6,'Male','Tibetan Mastiff','Brown','No','No','98980'),('Shubhrato',8,'Male','Shin Tzu','White','Yes','Yes','45687');
/*!40000 ALTER TABLE `dog_details` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `donors_details`
--

DROP TABLE IF EXISTS `donors_details`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `donors_details` (
  `donor_name` varchar(30) DEFAULT NULL,
  `amount_donated` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `donors_details`
--

LOCK TABLES `donors_details` WRITE;
/*!40000 ALTER TABLE `donors_details` DISABLE KEYS */;
INSERT INTO `donors_details` VALUES ('Neha',670),('nritya',800),('Shubh',900),('Mahi',900),('Brudy',890),('Sanjay',460);
/*!40000 ALTER TABLE `donors_details` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `drink_menu`
--

DROP TABLE IF EXISTS `drink_menu`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `drink_menu` (
  `Drink` varchar(30) DEFAULT NULL,
  `Cost` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `drink_menu`
--

LOCK TABLES `drink_menu` WRITE;
/*!40000 ALTER TABLE `drink_menu` DISABLE KEYS */;
INSERT INTO `drink_menu` VALUES ('Cuppucinno',430),('Mocha',70),('Strawberry Shake',560);
/*!40000 ALTER TABLE `drink_menu` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `food_menu`
--

DROP TABLE IF EXISTS `food_menu`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `food_menu` (
  `Food` varchar(30) DEFAULT NULL,
  `Cost` int DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `food_menu`
--

LOCK TABLES `food_menu` WRITE;
/*!40000 ALTER TABLE `food_menu` DISABLE KEYS */;
INSERT INTO `food_menu` VALUES ('Burger',250),('Sandwich',230),('Noodles',150);
/*!40000 ALTER TABLE `food_menu` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `health_advice`
--

DROP TABLE IF EXISTS `health_advice`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `health_advice` (
  `age` varchar(5) DEFAULT NULL,
  `BREED` varchar(100) DEFAULT NULL,
  `advice` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `health_advice`
--

LOCK TABLES `health_advice` WRITE;
/*!40000 ALTER TABLE `health_advice` DISABLE KEYS */;
INSERT INTO `health_advice` VALUES ('0-1','labrador','Feed balanced meals in small portions and visit the vet regularly'),('+1-7','labrador','provide mental stimulation through play , practice good dental care'),('+7-13','labrador','offer comfortable resting space and practice coat care'),('0-1','Shin tzu','encourage gentle play and socialization'),('+1-7','Shin tzu','Maintain healthy weight'),('+7-13','Shin tzu','Practice coat care and give plenty of love'),('0-1','GSD','Encourage gentle play'),('+1-7','GSD','Offer mental stimulation through gentle play'),('+7-13','GSD','Schedule regular vet visits'),('0-1','Indie','Feed small , balanced meals frequently'),('+1-7','Indie','Provide daily exercise to maintain a healthy weight'),('7+-13','Indie','Ensure required mobility and give extra love'),('0-1','others','Encourage gentle play and socialization'),('+1-7','others','Offer mental stimulation and feed balanced diet'),('+7-13','others','Give extra love and care to the elderly in his golden years');
/*!40000 ALTER TABLE `health_advice` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `packet_food_section`
--

DROP TABLE IF EXISTS `packet_food_section`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `packet_food_section` (
  `packet_food_name` varchar(30) NOT NULL,
  `quantity` varchar(10) DEFAULT NULL,
  `price` int DEFAULT NULL,
  PRIMARY KEY (`packet_food_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `packet_food_section`
--

LOCK TABLES `packet_food_section` WRITE;
/*!40000 ALTER TABLE `packet_food_section` DISABLE KEYS */;
INSERT INTO `packet_food_section` VALUES ('Dental Bones','500 g',780),('Dental Sticks','800g',780),('Pedigree','1 kg',780);
/*!40000 ALTER TABLE `packet_food_section` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `reviews_suggestions`
--

DROP TABLE IF EXISTS `reviews_suggestions`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `reviews_suggestions` (
  `reviewer` varchar(30) DEFAULT NULL,
  `review_or_suggestion` varchar(150) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `reviews_suggestions`
--

LOCK TABLES `reviews_suggestions` WRITE;
/*!40000 ALTER TABLE `reviews_suggestions` DISABLE KEYS */;
INSERT INTO `reviews_suggestions` VALUES ('Anshika','Extremely good services'),('Arundita','Liked the management through online software TTC'),('Ameya','Food was amazing'),('Sneha','Great services');
/*!40000 ALTER TABLE `reviews_suggestions` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `staff_details`
--

DROP TABLE IF EXISTS `staff_details`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `staff_details` (
  `name` varchar(20) DEFAULT NULL,
  `age` int DEFAULT NULL,
  `phno` char(10) DEFAULT NULL,
  `shift` varchar(50) DEFAULT NULL,
  `address` varchar(50) DEFAULT NULL,
  `post` varchar(20) DEFAULT NULL,
  `salary` varchar(5) DEFAULT NULL,
  `emplid` char(5) NOT NULL,
  PRIMARY KEY (`emplid`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `staff_details`
--

LOCK TABLES `staff_details` WRITE;
/*!40000 ALTER TABLE `staff_details` DISABLE KEYS */;
INSERT INTO `staff_details` VALUES ('Charley',45,'9876987667','8:00 a.m. - 5:00 p.m.','12 Birch St','Cafe Manager','90000','12345'),('Ayush',34,'7897896767','10:00a.m. - 7:00p.m.','Miami Palace','Dog Care Assistant','34000','45454'),('Ayush',32,'6767679898','10:00a.m.-9:00a.m.','OMaple St','HR','7890','56567'),('Ram',54,'9876543219','7:00a.m.-8:00p.m.','Styla Streets','Superviser','7800','78787'),('Dev',56,'9877656543','3:00p.m.-7:00a.m.','Oak Lane','Head Chef','8900','98706'),('Anaya',67,'2434535560','5:00p.m.-9:00p.m.','Meera Rd','hair dresser of dogs','9000','98709'),('Ramya',25,'9765445679','7:30 a.m. - 6:00p.m.','Berry Colony','Guard','12000','98798');
/*!40000 ALTER TABLE `staff_details` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-11-15 23:11:39
