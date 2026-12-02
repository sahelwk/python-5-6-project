/*M!999999\- enable the sandbox mode */ 
-- MariaDB dump 10.19  Distrib 10.11.19-MariaDB, for Win64 (AMD64)
--
-- Host: localhost    Database: hospital_management
-- ------------------------------------------------------
-- Server version	10.11.19-MariaDB

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `appointments`
--

DROP TABLE IF EXISTS `appointments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `appointments` (
  `appointment_id` int(11) NOT NULL AUTO_INCREMENT,
  `patient_id` int(11) DEFAULT NULL,
  `doctor_id` int(11) DEFAULT NULL,
  `appointment_date` date NOT NULL,
  `appointment_time` time NOT NULL,
  `status` enum('Booked','Completed','Cancelled') DEFAULT NULL,
  PRIMARY KEY (`appointment_id`),
  KEY `patient_id` (`patient_id`),
  KEY `doctor_id` (`doctor_id`),
  CONSTRAINT `appointments_ibfk_1` FOREIGN KEY (`patient_id`) REFERENCES `patients` (`patient_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `appointments_ibfk_2` FOREIGN KEY (`doctor_id`) REFERENCES `doctors` (`doctor_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `appointments`
--

LOCK TABLES `appointments` WRITE;
/*!40000 ALTER TABLE `appointments` DISABLE KEYS */;
INSERT INTO `appointments` VALUES
(1,1,1,'2026-11-01','08:30:00','Completed'),
(2,2,2,'2026-11-02','09:00:00','Completed'),
(3,3,3,'2026-11-03','10:00:00','Completed'),
(4,4,4,'2026-11-04','11:00:00','Completed'),
(5,5,5,'2026-11-05','08:30:00','Completed'),
(6,6,6,'2026-11-06','09:30:00','Cancelled'),
(7,7,7,'2026-11-07','10:30:00','Completed'),
(8,8,8,'2026-11-08','11:30:00','Completed'),
(9,9,9,'2026-11-09','08:00:00','Booked'),
(10,10,10,'2026-11-10','09:00:00','Booked'),
(11,11,11,'2026-11-11','10:00:00','Completed'),
(12,12,12,'2026-11-12','11:00:00','Cancelled'),
(13,13,13,'2026-11-13','08:30:00','Completed'),
(14,14,14,'2026-11-14','09:30:00','Booked'),
(15,15,15,'2026-11-15','10:30:00','Completed'),
(16,16,16,'2026-11-16','11:30:00','Booked'),
(17,17,17,'2026-11-17','08:00:00','Completed'),
(18,18,18,'2026-11-18','09:00:00','Cancelled'),
(19,19,19,'2026-11-19','10:00:00','Booked'),
(20,20,20,'2026-11-20','11:00:00','Completed');
/*!40000 ALTER TABLE `appointments` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `bills`
--

DROP TABLE IF EXISTS `bills`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `bills` (
  `bill_id` int(11) NOT NULL AUTO_INCREMENT,
  `patient_id` int(11) DEFAULT NULL,
  `consultation_fee` decimal(10,2) DEFAULT 0.00,
  `service_charge` decimal(10,2) DEFAULT 0.00,
  `total_amount` decimal(10,2) GENERATED ALWAYS AS (`consultation_fee` + `service_charge`) STORED,
  `payment_status` enum('Paid','Unpaid','Partial') DEFAULT NULL,
  `bill_date` date DEFAULT NULL,
  PRIMARY KEY (`bill_id`),
  KEY `patient_id` (`patient_id`),
  CONSTRAINT `bills_ibfk_1` FOREIGN KEY (`patient_id`) REFERENCES `patients` (`patient_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `bills`
--

LOCK TABLES `bills` WRITE;
/*!40000 ALTER TABLE `bills` DISABLE KEYS */;
INSERT INTO `bills` VALUES
(1,1,500.00,100.00,600.00,'Paid','2026-11-01'),
(2,2,400.00,150.00,550.00,'Paid','2026-11-02'),
(3,3,300.00,50.00,350.00,'Unpaid','2026-11-03'),
(4,4,450.00,100.00,550.00,'Partial','2026-11-04'),
(5,5,600.00,200.00,800.00,'Paid','2026-11-05'),
(6,6,350.00,100.00,450.00,'Unpaid','2026-11-06'),
(7,7,250.00,150.00,400.00,'Paid','2026-11-07'),
(8,8,400.00,100.00,500.00,'Paid','2026-11-08'),
(9,9,700.00,250.00,950.00,'Partial','2026-11-09'),
(10,10,500.00,100.00,600.00,'Unpaid','2026-11-10'),
(11,11,350.00,100.00,450.00,'Paid','2026-11-11'),
(12,12,300.00,50.00,350.00,'Paid','2026-11-12'),
(13,13,550.00,150.00,700.00,'Unpaid','2026-11-13'),
(14,14,450.00,100.00,550.00,'Partial','2026-11-14'),
(15,15,250.00,100.00,350.00,'Paid','2026-11-15'),
(16,16,400.00,150.00,550.00,'Unpaid','2026-11-16'),
(17,17,650.00,200.00,850.00,'Paid','2026-11-17'),
(18,18,500.00,100.00,600.00,'Partial','2026-11-18'),
(19,19,350.00,100.00,450.00,'Unpaid','2026-11-19'),
(20,20,300.00,100.00,400.00,'Paid','2026-11-20');
/*!40000 ALTER TABLE `bills` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `doctor_schedules`
--

DROP TABLE IF EXISTS `doctor_schedules`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `doctor_schedules` (
  `schedule_id` int(11) NOT NULL AUTO_INCREMENT,
  `doctor_id` int(11) DEFAULT NULL,
  `working_day` varchar(15) DEFAULT NULL,
  `start_time` time DEFAULT NULL,
  `end_time` time DEFAULT NULL,
  PRIMARY KEY (`schedule_id`),
  KEY `doctor_id` (`doctor_id`),
  CONSTRAINT `doctor_schedules_ibfk_1` FOREIGN KEY (`doctor_id`) REFERENCES `doctors` (`doctor_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `doctor_schedules`
--

LOCK TABLES `doctor_schedules` WRITE;
/*!40000 ALTER TABLE `doctor_schedules` DISABLE KEYS */;
INSERT INTO `doctor_schedules` VALUES
(1,1,'Monday','08:00:00','14:00:00'),
(2,2,'Tuesday','09:00:00','15:00:00'),
(3,3,'Wednesday','08:00:00','14:00:00'),
(4,4,'Thursday','10:00:00','16:00:00'),
(5,5,'Friday','08:00:00','12:00:00'),
(6,6,'Saturday','09:00:00','15:00:00'),
(7,7,'Sunday','08:00:00','14:00:00'),
(8,8,'Monday','10:00:00','16:00:00'),
(9,9,'Tuesday','08:00:00','14:00:00'),
(10,10,'Wednesday','09:00:00','15:00:00'),
(11,11,'Thursday','08:00:00','14:00:00'),
(12,12,'Friday','08:00:00','12:00:00'),
(13,13,'Saturday','10:00:00','16:00:00'),
(14,14,'Sunday','09:00:00','15:00:00'),
(15,15,'Monday','08:00:00','14:00:00'),
(16,16,'Tuesday','10:00:00','16:00:00'),
(17,17,'Wednesday','08:00:00','14:00:00'),
(18,18,'Thursday','09:00:00','15:00:00'),
(19,19,'Friday','08:00:00','12:00:00'),
(20,20,'Saturday','09:00:00','15:00:00');
/*!40000 ALTER TABLE `doctor_schedules` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `doctors`
--

DROP TABLE IF EXISTS `doctors`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `doctors` (
  `doctor_id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `specialization` varchar(100) DEFAULT NULL,
  `phone_number` varchar(20) DEFAULT NULL,
  PRIMARY KEY (`doctor_id`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `doctors`
--

LOCK TABLES `doctors` WRITE;
/*!40000 ALTER TABLE `doctors` DISABLE KEYS */;
INSERT INTO `doctors` VALUES
(1,'Dr. Ahmad','Cardiology','0791000001'),
(2,'Dr. Ali','Neurology','0791000002'),
(3,'Dr. Fatima','Pediatrics','0791000003'),
(4,'Dr. Maryam','Dermatology','0791000004'),
(5,'Dr. Hassan','Orthopedics','0791000005'),
(6,'Dr. Zahra','Gynecology','0791000006'),
(7,'Dr. Omar','Dentistry','0791000007'),
(8,'Dr. Aisha','Ophthalmology','0791000008'),
(9,'Dr. Bilal','Cardiology','0791000009'),
(10,'Dr. Sara','Neurology','0791000010'),
(11,'Dr. Khalid','Pediatrics','0791000011'),
(12,'Dr. Nadia','Dermatology','0791000012'),
(13,'Dr. Yusuf','Orthopedics','0791000013'),
(14,'Dr. Laila','Gynecology','0791000014'),
(15,'Dr. Hamid','Dentistry','0791000015'),
(16,'Dr. Roya','Ophthalmology','0791000016'),
(17,'Dr. Farid','Cardiology','0791000017'),
(18,'Dr. Mina','Neurology','0791000018'),
(19,'Dr. Tariq','Pediatrics','0791000019'),
(20,'Dr. Shabnam','Dermatology','0791000020');
/*!40000 ALTER TABLE `doctors` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `medical_records`
--

DROP TABLE IF EXISTS `medical_records`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `medical_records` (
  `record_id` int(11) NOT NULL AUTO_INCREMENT,
  `patient_id` int(11) DEFAULT NULL,
  `doctor_id` int(11) DEFAULT NULL,
  `diagnosis` text DEFAULT NULL,
  `treatment_notes` text DEFAULT NULL,
  `record_date` date DEFAULT NULL,
  PRIMARY KEY (`record_id`),
  KEY `patient_id` (`patient_id`),
  KEY `doctor_id` (`doctor_id`),
  CONSTRAINT `medical_records_ibfk_1` FOREIGN KEY (`patient_id`) REFERENCES `patients` (`patient_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `medical_records_ibfk_2` FOREIGN KEY (`doctor_id`) REFERENCES `doctors` (`doctor_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `medical_records`
--

LOCK TABLES `medical_records` WRITE;
/*!40000 ALTER TABLE `medical_records` DISABLE KEYS */;
INSERT INTO `medical_records` VALUES
(1,1,1,'High Blood Pressure','Blood pressure medication prescribed','2026-11-01'),
(2,2,2,'Migraine','Rest and prescribed medication','2026-11-02'),
(3,3,3,'Common Cold','Fluids and rest recommended','2026-11-03'),
(4,4,4,'Skin Allergy','Antihistamine prescribed','2026-11-04'),
(5,5,5,'Knee Pain','Physical therapy recommended','2026-11-05'),
(6,6,6,'Routine Checkup','General health examination','2026-11-06'),
(7,7,7,'Tooth Decay','Dental filling performed','2026-11-07'),
(8,8,8,'Eye Infection','Eye drops prescribed','2026-11-08'),
(9,9,9,'Chest Pain','Further cardiac examination advised','2026-11-09'),
(10,10,10,'Headache','Medication prescribed','2026-11-10'),
(11,11,11,'Fever','Temperature monitoring advised','2026-11-11'),
(12,12,12,'Acne','Skin care treatment prescribed','2026-11-12'),
(13,13,13,'Back Pain','Exercise and physiotherapy recommended','2026-11-13'),
(14,14,14,'Routine Checkup','Gynecological examination completed','2026-11-14'),
(15,15,15,'Toothache','Dental treatment completed','2026-11-15'),
(16,16,16,'Vision Problem','Eye examination completed','2026-11-16'),
(17,17,17,'Heart Palpitations','ECG examination recommended','2026-11-17'),
(18,18,18,'Nerve Pain','Further examination required','2026-11-18'),
(19,19,19,'Child Fever','Medication prescribed','2026-11-19'),
(20,20,20,'Eczema','Skin treatment prescribed','2026-11-20');
/*!40000 ALTER TABLE `medical_records` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `medicine_sale_items`
--

DROP TABLE IF EXISTS `medicine_sale_items`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `medicine_sale_items` (
  `item_id` int(11) NOT NULL AUTO_INCREMENT,
  `sale_id` int(11) DEFAULT NULL,
  `medicine_id` int(11) DEFAULT NULL,
  `quantity` int(11) NOT NULL,
  `unit_price` decimal(10,2) NOT NULL,
  PRIMARY KEY (`item_id`),
  KEY `sale_id` (`sale_id`),
  KEY `medicine_id` (`medicine_id`),
  CONSTRAINT `medicine_sale_items_ibfk_1` FOREIGN KEY (`sale_id`) REFERENCES `medicine_sales` (`sale_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  CONSTRAINT `medicine_sale_items_ibfk_2` FOREIGN KEY (`medicine_id`) REFERENCES `medicines` (`medicine_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=65 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `medicine_sale_items`
--

LOCK TABLES `medicine_sale_items` WRITE;
/*!40000 ALTER TABLE `medicine_sale_items` DISABLE KEYS */;
INSERT INTO `medicine_sale_items` VALUES
(21,1,1,2,5.00),
(22,1,3,1,8.00),
(23,1,10,2,5.00),
(24,2,2,2,12.00),
(25,2,4,2,6.00),
(26,3,3,3,8.00),
(27,3,5,1,10.00),
(28,4,1,2,5.00),
(29,4,4,1,6.00),
(30,4,7,2,4.00),
(31,5,5,2,10.00),
(32,5,8,1,15.00),
(33,6,6,2,9.00),
(34,6,10,2,5.00),
(35,7,7,5,4.00),
(36,7,9,2,7.00),
(37,7,15,1,8.00),
(38,8,8,2,15.00),
(39,8,12,1,18.00),
(40,9,9,3,7.00),
(41,9,11,2,11.00),
(42,9,14,1,14.00),
(43,10,10,3,5.00),
(44,10,15,1,8.00),
(45,11,11,2,11.00),
(46,11,1,1,5.00),
(47,12,12,1,18.00),
(48,12,4,1,6.00),
(49,13,13,2,13.00),
(50,13,3,1,8.00),
(51,14,14,1,14.00),
(52,14,2,1,12.00),
(53,15,15,2,8.00),
(54,15,7,1,4.00),
(55,16,16,2,25.00),
(56,16,10,1,5.00),
(57,17,17,2,16.00),
(58,17,5,1,10.00),
(59,18,18,1,20.00),
(60,18,9,2,7.00),
(61,19,19,2,12.00),
(62,19,1,1,5.00),
(63,20,20,1,9.00),
(64,20,6,1,9.00);
/*!40000 ALTER TABLE `medicine_sale_items` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `medicine_sales`
--

DROP TABLE IF EXISTS `medicine_sales`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `medicine_sales` (
  `sale_id` int(11) NOT NULL AUTO_INCREMENT,
  `patient_id` int(11) DEFAULT NULL,
  `sale_date` datetime DEFAULT current_timestamp(),
  `total_amount` decimal(10,2) DEFAULT 0.00,
  PRIMARY KEY (`sale_id`),
  KEY `patient_id` (`patient_id`),
  CONSTRAINT `medicine_sales_ibfk_1` FOREIGN KEY (`patient_id`) REFERENCES `patients` (`patient_id`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `medicine_sales`
--

LOCK TABLES `medicine_sales` WRITE;
/*!40000 ALTER TABLE `medicine_sales` DISABLE KEYS */;
INSERT INTO `medicine_sales` VALUES
(1,1,'2026-11-01 09:00:00',20.00),
(2,2,'2026-11-02 10:00:00',36.00),
(3,3,'2026-11-03 11:00:00',16.00),
(4,4,'2026-11-04 12:00:00',24.00),
(5,5,'2026-11-05 09:30:00',30.00),
(6,6,'2026-11-06 10:30:00',18.00),
(7,7,'2026-11-07 11:30:00',40.00),
(8,8,'2026-11-08 12:30:00',28.00),
(9,9,'2026-11-09 09:00:00',45.00),
(10,10,'2026-11-10 10:00:00',25.00),
(11,11,'2026-11-11 11:00:00',22.00),
(12,12,'2026-11-12 12:00:00',18.00),
(13,13,'2026-11-13 09:30:00',32.00),
(14,14,'2026-11-14 10:30:00',26.00),
(15,15,'2026-11-15 11:30:00',15.00),
(16,16,'2026-11-16 12:30:00',50.00),
(17,17,'2026-11-17 09:00:00',42.00),
(18,18,'2026-11-18 10:00:00',35.00),
(19,19,'2026-11-19 11:00:00',27.00),
(20,20,'2026-11-20 12:00:00',19.00);
/*!40000 ALTER TABLE `medicine_sales` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `medicines`
--

DROP TABLE IF EXISTS `medicines`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `medicines` (
  `medicine_id` int(11) NOT NULL AUTO_INCREMENT,
  `medicine_name` varchar(100) NOT NULL,
  `category` varchar(100) DEFAULT NULL,
  `quantity` int(11) DEFAULT 0,
  `price` decimal(10,2) NOT NULL,
  `expiration_date` date DEFAULT NULL,
  PRIMARY KEY (`medicine_id`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `medicines`
--

LOCK TABLES `medicines` WRITE;
/*!40000 ALTER TABLE `medicines` DISABLE KEYS */;
INSERT INTO `medicines` VALUES
(1,'Paracetamol','Painkiller',100,5.00,'2027-12-31'),
(2,'Amoxicillin','Antibiotic',80,12.00,'2027-06-30'),
(3,'Ibuprofen','Painkiller',90,8.00,'2028-01-31'),
(4,'Cetirizine','Antihistamine',70,6.00,'2027-09-30'),
(5,'Omeprazole','Antacid',60,10.00,'2028-03-31'),
(6,'Metformin','Diabetes',50,9.00,'2027-11-30'),
(7,'Aspirin','Painkiller',120,4.00,'2028-05-31'),
(8,'Azithromycin','Antibiotic',65,15.00,'2027-08-31'),
(9,'Loratadine','Antihistamine',75,7.00,'2028-02-28'),
(10,'Vitamin C','Supplement',100,5.00,'2028-06-30'),
(11,'Diclofenac','Painkiller',55,11.00,'2027-10-31'),
(12,'Salbutamol','Respiratory',40,18.00,'2027-07-31'),
(13,'Losartan','Blood Pressure',45,13.00,'2028-04-30'),
(14,'Atorvastatin','Cholesterol',50,14.00,'2027-12-31'),
(15,'Calcium','Supplement',85,8.00,'2028-07-31'),
(16,'Insulin','Diabetes',30,25.00,'2027-05-31'),
(17,'Doxycycline','Antibiotic',60,16.00,'2028-01-31'),
(18,'Multivitamin','Supplement',90,20.00,'2028-08-31'),
(19,'Cough Syrup','Respiratory',35,12.00,'2027-04-30'),
(20,'Antacid Syrup','Antacid',50,9.00,'2027-03-31');
/*!40000 ALTER TABLE `medicines` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `patients`
--

DROP TABLE IF EXISTS `patients`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `patients` (
  `patient_id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `age` int(11) DEFAULT NULL,
  `gender` enum('Male','Female') DEFAULT NULL,
  `phone_number` varchar(20) DEFAULT NULL,
  `address` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`patient_id`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `patients`
--

LOCK TABLES `patients` WRITE;
/*!40000 ALTER TABLE `patients` DISABLE KEYS */;
INSERT INTO `patients` VALUES
(1,'Ahmad',25,'Male','0701234567','Kabul'),
(2,'Ali',30,'Male','0702345678','Herat'),
(3,'Fatima',22,'Female','0703456789','Kabul'),
(4,'Maryam',28,'Female','0704567890','Mazar'),
(5,'Hassan',45,'Male','0705678901','Kandahar'),
(6,'Zahra',19,'Female','0706789012','Kabul'),
(7,'Omar',35,'Male','0707890123','Herat'),
(8,'Aisha',27,'Female','0708901234','Jalalabad'),
(9,'Bilal',40,'Male','0709012345','Kabul'),
(10,'Sara',32,'Female','0710123456','Mazar'),
(11,'Khalid',50,'Male','0711234567','Kandahar'),
(12,'Nadia',24,'Female','0712345678','Herat'),
(13,'Yusuf',29,'Male','0713456789','Kabul'),
(14,'Laila',38,'Female','0714567890','Jalalabad'),
(15,'Hamid',55,'Male','0715678901','Kabul'),
(16,'Roya',21,'Female','0716789012','Mazar'),
(17,'Farid',33,'Male','0717890123','Herat'),
(18,'Mina',26,'Female','0718901234','Kabul'),
(19,'Tariq',42,'Male','0719012345','Kandahar'),
(20,'Shabnam',31,'Female','0720123456','Jalalabad');
/*!40000 ALTER TABLE `patients` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-02 15:15:45
