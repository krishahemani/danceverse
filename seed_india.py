"""
python seed_india.py
Inserts 100+ dance academies across India with age groups.
"""
from app import app, db, Academy, DanceClass

ACADEMIES = [

  # ── MAHARASHTRA ──────────────────────────────────────────────────────────
  {
    "name":"Mumbai Dance Hub","address":"Bandra West","city":"Mumbai","state":"Maharashtra",
    "phone":"9112345678","email":"hello@mumbaidancehub.in","latitude":19.0596,"longitude":72.8295,
    "rating":4.5,"is_verified":True,
    "description":"Bollywood and Western dance studio in the heart of Mumbai.",
    "image_url":"https://images.unsplash.com/photo-1524594152303-9fd13543fe6e?w=800",
    "classes":[
      {"style":"Bollywood","level":"Beginner","age_group":"Adults (18+)","timing":"Daily 7pm-8pm","fee_monthly":2000,"fee_demo":250,"duration":"1 hr","instructor":"Deepa Nair","seats_left":10},
      {"style":"Contemporary","level":"Advanced","age_group":"Teens (13–17)","timing":"Mon/Wed 9am-10:30am","fee_monthly":2500,"fee_demo":300,"duration":"90 min","instructor":"Arjun Kapoor","seats_left":6},
      {"style":"Hip Hop","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat 11am-12pm","fee_monthly":1800,"fee_demo":200,"duration":"1 hr","instructor":"Rocky D.","seats_left":8},
    ]
  },
  {
    "name":"Pune Dance Factory","address":"FC Road, Shivajinagar","city":"Pune","state":"Maharashtra",
    "phone":"9823456789","email":"info@punedancefactory.in","latitude":18.5204,"longitude":73.8567,
    "rating":4.4,"is_verified":True,
    "description":"Zumba, Hip Hop and contemporary dance in Pune.",
    "image_url":"https://images.unsplash.com/photo-1508807526345-15e9b5f4eaff?w=800",
    "classes":[
      {"style":"Zumba","level":"All Levels","age_group":"Adults (18+)","timing":"Mon/Wed/Fri 6am-7am","fee_monthly":1600,"fee_demo":200,"duration":"1 hr","instructor":"Sneha Joshi","seats_left":15},
      {"style":"Hip Hop","level":"Beginner","age_group":"Teens (13–17)","timing":"Tue/Thu 6pm-7pm","fee_monthly":1800,"fee_demo":200,"duration":"1 hr","instructor":"Ajay Desai","seats_left":8},
    ]
  },
  {
    "name":"Nagpur Nrithya Kala","address":"Dharampeth","city":"Nagpur","state":"Maharashtra",
    "phone":"9765432100","email":"nrithya@nagpur.in","latitude":21.1458,"longitude":79.0882,
    "rating":4.2,"is_verified":True,
    "description":"Classical Bharatnatyam and Lavani in central India.",
    "image_url":"https://images.unsplash.com/photo-1518834107812-67b0b7c58434?w=800",
    "classes":[
      {"style":"Bharatnatyam","level":"Beginner","age_group":"Kids (5–12)","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1400,"fee_demo":150,"duration":"1 hr","instructor":"Rashmi Bhatt","seats_left":9},
      {"style":"Lavani","level":"All Levels","age_group":"Adults (18+)","timing":"Sat/Sun 9am-10am","fee_monthly":1200,"fee_demo":100,"duration":"1 hr","instructor":"Shobha Pawar","seats_left":12},
    ]
  },
  {
    "name":"Nashik Rhythms Studio","address":"College Road, Nashik","city":"Nashik","state":"Maharashtra",
    "phone":"9822111222","email":"rhythms@nashik.in","latitude":19.9975,"longitude":73.7898,
    "rating":4.1,"is_verified":True,
    "description":"Bollywood and folk dance in the wine capital of India.",
    "image_url":"https://images.unsplash.com/photo-1547153760-18fc86324498?w=800",
    "classes":[
      {"style":"Bollywood","level":"Beginner","age_group":"All Ages","timing":"Daily 6pm-7pm","fee_monthly":1400,"fee_demo":150,"duration":"1 hr","instructor":"Komal Patil","seats_left":14},
      {"style":"Folk Dance","level":"All Levels","age_group":"Kids (5–12)","timing":"Sat/Sun 9am-10am","fee_monthly":1000,"fee_demo":100,"duration":"1 hr","instructor":"Suresh More","seats_left":16},
    ]
  },
  {
    "name":"Thane Western Dance Hub","address":"Vasant Vihar, Thane","city":"Thane","state":"Maharashtra",
    "phone":"9821333444","email":"western@thanehub.in","latitude":19.2183,"longitude":72.9781,
    "rating":4.3,"is_verified":False,
    "description":"Western dance styles for all ages in Thane.",
    "image_url":"https://images.unsplash.com/photo-1545959570-a94084071b5d?w=800",
    "classes":[
      {"style":"Hip Hop","level":"Intermediate","age_group":"Teens (13–17)","timing":"Mon/Wed/Fri 6pm-7pm","fee_monthly":1700,"fee_demo":200,"duration":"1 hr","instructor":"Kunal Shah","seats_left":10},
      {"style":"Salsa","level":"Beginner","age_group":"Adults (18+)","timing":"Fri/Sat 8pm-9pm","fee_monthly":2000,"fee_demo":250,"duration":"1 hr","instructor":"Rosa Fernandes","seats_left":8},
    ]
  },

  # ── GUJARAT ──────────────────────────────────────────────────────────────
  {
    "name":"Rhythm Roots Academy","address":"Satellite Rd","city":"Ahmedabad","state":"Gujarat",
    "phone":"9876543210","email":"info@rhythmroots.in","latitude":23.0225,"longitude":72.5714,
    "rating":4.7,"is_verified":True,
    "description":"Gujarat's premier dance academy with 15+ years of excellence.",
    "image_url":"https://images.unsplash.com/photo-1547153760-18fc86324498?w=800",
    "classes":[
      {"style":"Bharatnatyam","level":"Beginner","age_group":"Kids (5–12)","timing":"Mon/Wed/Fri 6pm-7pm","fee_monthly":1500,"fee_demo":200,"duration":"1 hr","instructor":"Priya Sharma","seats_left":5},
      {"style":"Hip Hop","level":"Intermediate","age_group":"Teens (13–17)","timing":"Tue/Thu/Sat 5pm-6pm","fee_monthly":1800,"fee_demo":200,"duration":"1 hr","instructor":"Rahul Mehta","seats_left":8},
      {"style":"Garba","level":"All Levels","age_group":"All Ages","timing":"Sat/Sun 7am-8am","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Asha Patel","seats_left":12},
    ]
  },
  {
    "name":"Surat Dance Studio","address":"Adajan","city":"Surat","state":"Gujarat",
    "phone":"9898123456","email":"dance@suratarts.in","latitude":21.1702,"longitude":72.8311,
    "rating":4.3,"is_verified":True,
    "description":"Garba and Dandiya for all age groups in Surat.",
    "image_url":"https://images.unsplash.com/photo-1535525153412-5a42439a210d?w=800",
    "classes":[
      {"style":"Garba","level":"All Levels","age_group":"All Ages","timing":"Daily 6pm-7pm","fee_monthly":1100,"fee_demo":100,"duration":"1 hr","instructor":"Nita Vora","seats_left":20},
      {"style":"Dandiya","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat/Sun 5pm-6:30pm","fee_monthly":1000,"fee_demo":100,"duration":"90 min","instructor":"Kiran Shah","seats_left":18},
    ]
  },
  {
    "name":"Vadodara Nritya Bharati","address":"Alkapuri, Vadodara","city":"Vadodara","state":"Gujarat",
    "phone":"9825234567","email":"nritya@vadodara.in","latitude":22.3072,"longitude":73.1812,
    "rating":4.5,"is_verified":True,
    "description":"Classical and semi-classical dance in Vadodara's cultural hub.",
    "image_url":"https://images.unsplash.com/photo-1524594152303-9fd13543fe6e?w=800",
    "classes":[
      {"style":"Bharatnatyam","level":"All Levels","age_group":"Kids (5–12)","timing":"Tue/Thu/Sat 5pm-6pm","fee_monthly":1300,"fee_demo":150,"duration":"1 hr","instructor":"Meena Desai","seats_left":9},
      {"style":"Kathak","level":"Beginner","age_group":"Adults (18+)","timing":"Mon/Wed/Fri 6pm-7pm","fee_monthly":1500,"fee_demo":200,"duration":"1 hr","instructor":"Vinod Joshi","seats_left":7},
    ]
  },
  {
    "name":"Rajkot Dance Circle","address":"Kalawad Road, Rajkot","city":"Rajkot","state":"Gujarat",
    "phone":"9824567890","email":"circle@rajkotdance.in","latitude":22.3039,"longitude":70.8022,
    "rating":4.0,"is_verified":False,
    "description":"Folk and Bollywood dance for families in Rajkot.",
    "image_url":"https://images.unsplash.com/photo-1547153760-18fc86324498?w=800",
    "classes":[
      {"style":"Garba","level":"Beginner","age_group":"All Ages","timing":"Daily 7pm-8pm","fee_monthly":1000,"fee_demo":100,"duration":"1 hr","instructor":"Hetal Trivedi","seats_left":18},
      {"style":"Bollywood","level":"All Levels","age_group":"Teens (13–17)","timing":"Sat/Sun 10am-11am","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Pooja Raval","seats_left":12},
    ]
  },

  # ── DELHI / NCR ──────────────────────────────────────────────────────────
  {
    "name":"Delhi Rhythm Studio","address":"Lajpat Nagar","city":"New Delhi","state":"Delhi",
    "phone":"9811223344","email":"dance@delhirhythm.in","latitude":28.5665,"longitude":77.2431,
    "rating":4.3,"is_verified":True,
    "description":"Classical Kathak and modern street dance in Delhi.",
    "image_url":"https://images.unsplash.com/photo-1508807526345-15e9b5f4eaff?w=800",
    "classes":[
      {"style":"Kathak","level":"Beginner","age_group":"All Ages","timing":"Tue/Thu/Sat 5pm-6pm","fee_monthly":1700,"fee_demo":200,"duration":"1 hr","instructor":"Kavita Singh","seats_left":7},
      {"style":"Salsa","level":"All Levels","age_group":"Adults (18+)","timing":"Fri/Sat 8pm-9pm","fee_monthly":2200,"fee_demo":300,"duration":"1 hr","instructor":"Carlos Sharma","seats_left":4},
    ]
  },
  {
    "name":"Gurgaon Dance Academy","address":"DLF Phase 2","city":"Gurgaon","state":"Haryana",
    "phone":"9810987654","email":"hello@gurugram-dance.in","latitude":28.4595,"longitude":77.0266,
    "rating":4.6,"is_verified":True,
    "description":"Corporate-friendly evening sessions and weekend intensives.",
    "image_url":"https://images.unsplash.com/photo-1524594152303-9fd13543fe6e?w=800",
    "classes":[
      {"style":"Bollywood","level":"All Levels","age_group":"Adults (18+)","timing":"Mon-Fri 7:30pm-8:30pm","fee_monthly":2200,"fee_demo":300,"duration":"1 hr","instructor":"Riya Kapoor","seats_left":12},
      {"style":"Contemporary","level":"Advanced","age_group":"Teens (13–17)","timing":"Sat/Sun 10am-12pm","fee_monthly":2800,"fee_demo":400,"duration":"2 hr","instructor":"Nikhil Seth","seats_left":8},
    ]
  },
  {
    "name":"Noida Fusion Dance","address":"Sector 18, Noida","city":"Noida","state":"Uttar Pradesh",
    "phone":"9971234567","email":"fusion@noidadance.in","latitude":28.5355,"longitude":77.3910,
    "rating":4.1,"is_verified":True,
    "description":"Fusion dance blending East and West for all skill levels.",
    "image_url":"https://images.unsplash.com/photo-1545959570-a94084071b5d?w=800",
    "classes":[
      {"style":"Bollywood","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat/Sun 10am-11am","fee_monthly":1500,"fee_demo":150,"duration":"1 hr","instructor":"Pooja Rani","seats_left":14},
      {"style":"Hip Hop","level":"Intermediate","age_group":"Teens (13–17)","timing":"Mon/Wed/Fri 7pm-8pm","fee_monthly":2000,"fee_demo":250,"duration":"1 hr","instructor":"Sahil Verma","seats_left":10},
    ]
  },
  {
    "name":"Faridabad Step Up Studio","address":"NIT, Faridabad","city":"Faridabad","state":"Haryana",
    "phone":"9810111213","email":"stepup@faridabad.in","latitude":28.4089,"longitude":77.3178,
    "rating":4.0,"is_verified":False,
    "description":"Affordable dance classes for kids and teens in Faridabad.",
    "image_url":"https://images.unsplash.com/photo-1545959570-a94084071b5d?w=800",
    "classes":[
      {"style":"Hip Hop","level":"Beginner","age_group":"Kids (5–12)","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1300,"fee_demo":150,"duration":"1 hr","instructor":"Sunil Yadav","seats_left":15},
      {"style":"Bollywood","level":"All Levels","age_group":"All Ages","timing":"Sat/Sun 9am-10am","fee_monthly":1200,"fee_demo":100,"duration":"1 hr","instructor":"Renu Devi","seats_left":12},
    ]
  },

  # ── KARNATAKA ────────────────────────────────────────────────────────────
  {
    "name":"Bangalore Beats","address":"Koramangala 5th Block","city":"Bangalore","state":"Karnataka",
    "phone":"9900112233","email":"info@bangalorebeats.in","latitude":12.9352,"longitude":77.6245,
    "rating":4.8,"is_verified":True,
    "description":"South India's top Hip Hop and freestyle dance studio.",
    "image_url":"https://images.unsplash.com/photo-1545959570-a94084071b5d?w=800",
    "classes":[
      {"style":"Hip Hop","level":"All Levels","age_group":"Teens (13–17)","timing":"Mon/Wed/Fri 7pm-8pm","fee_monthly":1900,"fee_demo":250,"duration":"1 hr","instructor":"DJ Vikram","seats_left":9},
      {"style":"Freestyle","level":"Intermediate","age_group":"Adults (18+)","timing":"Sat/Sun 10am-11:30am","fee_monthly":2100,"fee_demo":300,"duration":"90 min","instructor":"Preethi Rao","seats_left":5},
      {"style":"Bollywood","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat 9am-10am","fee_monthly":1600,"fee_demo":200,"duration":"1 hr","instructor":"Swati M.","seats_left":10},
    ]
  },
  {
    "name":"Mysore Classical Arts","address":"Saraswathipuram","city":"Mysore","state":"Karnataka",
    "phone":"9844567890","email":"classical@mysorearts.in","latitude":12.2958,"longitude":76.6394,
    "rating":4.7,"is_verified":True,
    "description":"Heritage Bharatnatyam and Yakshagana in the cultural city.",
    "image_url":"https://images.unsplash.com/photo-1518834107812-67b0b7c58434?w=800",
    "classes":[
      {"style":"Bharatnatyam","level":"All Levels","age_group":"Kids (5–12)","timing":"Daily 6am-7am","fee_monthly":1300,"fee_demo":150,"duration":"1 hr","instructor":"Sunanda Devi","seats_left":8},
      {"style":"Yakshagana","level":"Beginner","age_group":"Adults (18+)","timing":"Sat/Sun 4pm-5:30pm","fee_monthly":1100,"fee_demo":100,"duration":"90 min","instructor":"Ravi Kumar","seats_left":10},
    ]
  },
  {
    "name":"Hubli Dance Universe","address":"Vidyanagar, Hubli","city":"Hubli","state":"Karnataka",
    "phone":"9844321098","email":"dance@hubliuniverse.in","latitude":15.3647,"longitude":75.1240,
    "rating":4.1,"is_verified":False,
    "description":"Western and folk dance for students and families in Hubli.",
    "image_url":"https://images.unsplash.com/photo-1535525153412-5a42439a210d?w=800",
    "classes":[
      {"style":"Bollywood","level":"Beginner","age_group":"All Ages","timing":"Tue/Thu/Sat 5pm-6pm","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Geetha H.","seats_left":13},
      {"style":"Folk Dance","level":"All Levels","age_group":"Kids (5–12)","timing":"Sun 9am-10am","fee_monthly":900,"fee_demo":100,"duration":"1 hr","instructor":"Basavaraj N.","seats_left":16},
    ]
  },

  # ── TAMIL NADU ───────────────────────────────────────────────────────────
  {
    "name":"Chennai Natyam Centre","address":"T. Nagar","city":"Chennai","state":"Tamil Nadu",
    "phone":"9444556677","email":"natyam@chennaics.in","latitude":13.0418,"longitude":80.2341,
    "rating":4.6,"is_verified":True,
    "description":"Premier Bharatnatyam and Kuchipudi. Arangetram preparation available.",
    "image_url":"https://images.unsplash.com/photo-1518834107812-67b0b7c58434?w=800",
    "classes":[
      {"style":"Bharatnatyam","level":"All Levels","age_group":"Kids (5–12)","timing":"Daily 6am-7am","fee_monthly":1400,"fee_demo":150,"duration":"1 hr","instructor":"Lakshmi N.","seats_left":8},
      {"style":"Kuchipudi","level":"Intermediate","age_group":"Teens (13–17)","timing":"Tue/Thu 5pm-6:30pm","fee_monthly":1600,"fee_demo":200,"duration":"90 min","instructor":"Meera Chandran","seats_left":6},
    ]
  },
  {
    "name":"Coimbatore Natyanjali","address":"RS Puram","city":"Coimbatore","state":"Tamil Nadu",
    "phone":"9443221100","email":"natyanjali@cbe.in","latitude":11.0168,"longitude":76.9558,
    "rating":4.4,"is_verified":True,
    "description":"Classical and folk Tamil dance traditions kept alive.",
    "image_url":"https://images.unsplash.com/photo-1547153760-18fc86324498?w=800",
    "classes":[
      {"style":"Bharatnatyam","level":"Beginner","age_group":"Kids (5–12)","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Anbu Selvi","seats_left":10},
      {"style":"Folk Dance","level":"All Levels","age_group":"All Ages","timing":"Sat/Sun 9am-10am","fee_monthly":1000,"fee_demo":100,"duration":"1 hr","instructor":"Murugan V.","seats_left":14},
    ]
  },
  {
    "name":"Madurai Kalaikoodam","address":"Anna Nagar, Madurai","city":"Madurai","state":"Tamil Nadu",
    "phone":"9443887766","email":"kalaikoodam@madurai.in","latitude":9.9252,"longitude":78.1198,
    "rating":4.3,"is_verified":True,
    "description":"Classical arts centre in the temple city of Madurai.",
    "image_url":"https://images.unsplash.com/photo-1524594152303-9fd13543fe6e?w=800",
    "classes":[
      {"style":"Bharatnatyam","level":"All Levels","age_group":"Kids (5–12)","timing":"Mon-Sat 6am-7am","fee_monthly":1100,"fee_demo":100,"duration":"1 hr","instructor":"Valli S.","seats_left":9},
      {"style":"Folk Dance","level":"Beginner","age_group":"Adults (18+)","timing":"Sun 9am-11am","fee_monthly":900,"fee_demo":100,"duration":"2 hr","instructor":"Selvan R.","seats_left":12},
    ]
  },
  {
    "name":"Trichy Nrithya Sangam","address":"Thillai Nagar, Trichy","city":"Tiruchirappalli","state":"Tamil Nadu",
    "phone":"9443112233","email":"nrithya@trichy.in","latitude":10.7905,"longitude":78.7047,
    "rating":4.2,"is_verified":False,
    "description":"Bharatnatyam and contemporary training in Trichy.",
    "image_url":"https://images.unsplash.com/photo-1545959570-a94084071b5d?w=800",
    "classes":[
      {"style":"Bharatnatyam","level":"Beginner","age_group":"Kids (5–12)","timing":"Tue/Thu/Sat 5pm-6pm","fee_monthly":1000,"fee_demo":100,"duration":"1 hr","instructor":"Mythili K.","seats_left":11},
      {"style":"Contemporary","level":"All Levels","age_group":"Teens (13–17)","timing":"Mon/Wed 6pm-7pm","fee_monthly":1300,"fee_demo":150,"duration":"1 hr","instructor":"Naveen P.","seats_left":8},
    ]
  },

  # ── TELANGANA ────────────────────────────────────────────────────────────
  {
    "name":"Hyderabad Dance Studio","address":"Banjara Hills Road No. 10","city":"Hyderabad","state":"Telangana",
    "phone":"9848765432","email":"studio@hydanceco.in","latitude":17.4126,"longitude":78.4071,
    "rating":4.5,"is_verified":True,
    "description":"Kuchipudi, Hip Hop, and Bollywood under one roof in Hyderabad.",
    "image_url":"https://images.unsplash.com/photo-1524594152303-9fd13543fe6e?w=800",
    "classes":[
      {"style":"Kuchipudi","level":"All Levels","age_group":"Adults (18+)","timing":"Mon/Wed/Fri 6pm-7pm","fee_monthly":1500,"fee_demo":200,"duration":"1 hr","instructor":"Anitha Reddy","seats_left":7},
      {"style":"Hip Hop","level":"Intermediate","age_group":"Teens (13–17)","timing":"Tue/Thu 6pm-7pm","fee_monthly":1800,"fee_demo":200,"duration":"1 hr","instructor":"Aakash D.","seats_left":9},
      {"style":"Bollywood","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat 5pm-6pm","fee_monthly":1400,"fee_demo":150,"duration":"1 hr","instructor":"Shreya M.","seats_left":12},
    ]
  },
  {
    "name":"Warangal Step Arts","address":"Hanamkonda, Warangal","city":"Warangal","state":"Telangana",
    "phone":"9848001122","email":"step@warangalarts.in","latitude":17.9784,"longitude":79.5941,
    "rating":4.0,"is_verified":False,
    "description":"Folk and classical dance for students in Warangal.",
    "image_url":"https://images.unsplash.com/photo-1518834107812-67b0b7c58434?w=800",
    "classes":[
      {"style":"Kuchipudi","level":"Beginner","age_group":"Kids (5–12)","timing":"Mon/Wed/Fri 4pm-5pm","fee_monthly":1000,"fee_demo":100,"duration":"1 hr","instructor":"Kamala Devi","seats_left":12},
      {"style":"Folk Dance","level":"All Levels","age_group":"All Ages","timing":"Sat/Sun 9am-10am","fee_monthly":800,"fee_demo":100,"duration":"1 hr","instructor":"Raju Yadav","seats_left":18},
    ]
  },

  # ── WEST BENGAL ──────────────────────────────────────────────────────────
  {
    "name":"Kolkata Dance Academy","address":"Park Street","city":"Kolkata","state":"West Bengal",
    "phone":"9333445566","email":"info@kolkatadance.in","latitude":22.5554,"longitude":88.3522,
    "rating":4.4,"is_verified":False,
    "description":"Rabindra Nritya and classical dance heritage.",
    "image_url":"https://images.unsplash.com/photo-1504609773096-104ff2c73ba4?w=800",
    "classes":[
      {"style":"Rabindra Nritya","level":"Beginner","age_group":"All Ages","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1300,"fee_demo":150,"duration":"1 hr","instructor":"Aditi Banerjee","seats_left":11},
      {"style":"Contemporary","level":"Beginner","age_group":"Teens (13–17)","timing":"Sat/Sun 9am-10am","fee_monthly":1500,"fee_demo":200,"duration":"1 hr","instructor":"Sayan Das","seats_left":7},
    ]
  },
  {
    "name":"Siliguri Folk Dance Centre","address":"Sevoke Road","city":"Siliguri","state":"West Bengal",
    "phone":"9933221100","email":"folk@siliguridance.in","latitude":26.7271,"longitude":88.3953,
    "rating":4.0,"is_verified":True,
    "description":"North Bengal folk dances including Chhau and tribal forms.",
    "image_url":"https://images.unsplash.com/photo-1535525153412-5a42439a210d?w=800",
    "classes":[
      {"style":"Folk Dance","level":"All Levels","age_group":"All Ages","timing":"Tue/Thu/Sat 4pm-5pm","fee_monthly":900,"fee_demo":100,"duration":"1 hr","instructor":"Bikash Rai","seats_left":15},
      {"style":"Chhau","level":"Beginner","age_group":"Teens (13–17)","timing":"Sun 10am-12pm","fee_monthly":1100,"fee_demo":100,"duration":"2 hr","instructor":"Tapas Ghosh","seats_left":10},
    ]
  },

  # ── RAJASTHAN ────────────────────────────────────────────────────────────
  {
    "name":"Jaipur Nrityagram","address":"Malviya Nagar","city":"Jaipur","state":"Rajasthan",
    "phone":"9414785623","email":"nrityagram@jaipur.in","latitude":26.8480,"longitude":75.8022,
    "rating":4.5,"is_verified":True,
    "description":"Classical Rajasthani folk and Kathak in the Pink City.",
    "image_url":"https://images.unsplash.com/photo-1535525153412-5a42439a210d?w=800",
    "classes":[
      {"style":"Kathak","level":"All Levels","age_group":"Adults (18+)","timing":"Mon/Wed/Fri 6pm-7pm","fee_monthly":1600,"fee_demo":200,"duration":"1 hr","instructor":"Sunita Kanwar","seats_left":8},
      {"style":"Ghoomar","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat/Sun 8am-9am","fee_monthly":1000,"fee_demo":100,"duration":"1 hr","instructor":"Raju Kumawat","seats_left":15},
    ]
  },
  {
    "name":"Udaipur Lake Dance Studio","address":"Near Fateh Sagar Lake","city":"Udaipur","state":"Rajasthan",
    "phone":"9414000321","email":"dance@udaipurlake.in","latitude":24.5854,"longitude":73.7125,
    "rating":4.6,"is_verified":True,
    "description":"Scenic rooftop studio for Rajasthani folk and Kathak.",
    "image_url":"https://images.unsplash.com/photo-1504609773096-104ff2c73ba4?w=800",
    "classes":[
      {"style":"Ghoomar","level":"All Levels","age_group":"All Ages","timing":"Tue/Thu/Sat 5pm-6pm","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Meena Rathore","seats_left":12},
      {"style":"Kathak","level":"Beginner","age_group":"Teens (13–17)","timing":"Mon/Wed/Fri 6pm-7pm","fee_monthly":1500,"fee_demo":200,"duration":"1 hr","instructor":"Yogesh Singh","seats_left":8},
    ]
  },
  {
    "name":"Jodhpur Desert Beat","address":"Ratanada, Jodhpur","city":"Jodhpur","state":"Rajasthan",
    "phone":"9414556677","email":"desert@jodhpurbeat.in","latitude":26.2389,"longitude":73.0243,
    "rating":4.2,"is_verified":True,
    "description":"Folk dance of the Thar Desert — Kalbeliya and Kalbelia training.",
    "image_url":"https://images.unsplash.com/photo-1547153760-18fc86324498?w=800",
    "classes":[
      {"style":"Folk Dance","level":"All Levels","age_group":"Adults (18+)","timing":"Daily 6pm-7pm","fee_monthly":1100,"fee_demo":100,"duration":"1 hr","instructor":"Devi Lal","seats_left":14},
      {"style":"Ghoomar","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat/Sun 9am-10am","fee_monthly":900,"fee_demo":100,"duration":"1 hr","instructor":"Pushpa Devi","seats_left":16},
    ]
  },

  # ── PUNJAB / CHANDIGARH ──────────────────────────────────────────────────
  {
    "name":"Chandigarh Bhangra Academy","address":"Sector 17","city":"Chandigarh","state":"Punjab",
    "phone":"9815678901","email":"bhangra@chandigarh.in","latitude":30.7333,"longitude":76.7794,
    "rating":4.7,"is_verified":True,
    "description":"Premier Bhangra and Giddha with state-level competition training.",
    "image_url":"https://images.unsplash.com/photo-1547153760-18fc86324498?w=800",
    "classes":[
      {"style":"Bhangra","level":"All Levels","age_group":"Adults (18+)","timing":"Mon/Wed/Fri 5pm-6:30pm","fee_monthly":1800,"fee_demo":200,"duration":"90 min","instructor":"Gurpreet Singh","seats_left":10},
      {"style":"Giddha","level":"Beginner","age_group":"Teens (13–17)","timing":"Tue/Thu 5pm-6pm","fee_monthly":1400,"fee_demo":150,"duration":"1 hr","instructor":"Harpreet Kaur","seats_left":12},
    ]
  },
  {
    "name":"Amritsar Naad Dance","address":"Lawrence Road, Amritsar","city":"Amritsar","state":"Punjab",
    "phone":"9815998877","email":"naad@amritsardance.in","latitude":31.6340,"longitude":74.8723,
    "rating":4.4,"is_verified":True,
    "description":"Bhangra, folk, and Bollywood near the Golden Temple city.",
    "image_url":"https://images.unsplash.com/photo-1524594152303-9fd13543fe6e?w=800",
    "classes":[
      {"style":"Bhangra","level":"Intermediate","age_group":"Teens (13–17)","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1500,"fee_demo":150,"duration":"1 hr","instructor":"Jaswant S.","seats_left":10},
      {"style":"Bollywood","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat/Sun 10am-11am","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Manpreet K.","seats_left":12},
    ]
  },

  # ── MADHYA PRADESH ───────────────────────────────────────────────────────
  {
    "name":"Bhopal Natyakala Kendra","address":"MP Nagar","city":"Bhopal","state":"Madhya Pradesh",
    "phone":"9425123456","email":"natyakala@bhopal.in","latitude":23.2599,"longitude":77.4126,
    "rating":4.2,"is_verified":True,
    "description":"Classical Kathak and tribal dance forms of central India.",
    "image_url":"https://images.unsplash.com/photo-1535525153412-5a42439a210d?w=800",
    "classes":[
      {"style":"Kathak","level":"All Levels","age_group":"Adults (18+)","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1300,"fee_demo":150,"duration":"1 hr","instructor":"Anjali Tiwari","seats_left":8},
      {"style":"Folk Dance","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat/Sun 8am-9am","fee_monthly":1000,"fee_demo":100,"duration":"1 hr","instructor":"Dinesh Pandey","seats_left":14},
    ]
  },
  {
    "name":"Indore Dance Hub","address":"Vijay Nagar","city":"Indore","state":"Madhya Pradesh",
    "phone":"9826543210","email":"hub@indoredance.in","latitude":22.7196,"longitude":75.8577,
    "rating":4.4,"is_verified":True,
    "description":"Bollywood, Salsa, and contemporary in the cleanest city of India.",
    "image_url":"https://images.unsplash.com/photo-1545959570-a94084071b5d?w=800",
    "classes":[
      {"style":"Bollywood","level":"Beginner","age_group":"All Ages","timing":"Daily 7pm-8pm","fee_monthly":1600,"fee_demo":200,"duration":"1 hr","instructor":"Meera Joshi","seats_left":12},
      {"style":"Salsa","level":"All Levels","age_group":"Adults (18+)","timing":"Fri/Sat 8pm-9:30pm","fee_monthly":2000,"fee_demo":300,"duration":"90 min","instructor":"Diego Sharma","seats_left":6},
    ]
  },
  {
    "name":"Jabalpur Nrithya Kala","address":"Napier Town, Jabalpur","city":"Jabalpur","state":"Madhya Pradesh",
    "phone":"9425778899","email":"nrithya@jabalpurkala.in","latitude":23.1815,"longitude":79.9864,
    "rating":4.0,"is_verified":False,
    "description":"Folk and classical dance in the marble city.",
    "image_url":"https://images.unsplash.com/photo-1518834107812-67b0b7c58434?w=800",
    "classes":[
      {"style":"Folk Dance","level":"All Levels","age_group":"All Ages","timing":"Tue/Thu/Sat 5pm-6pm","fee_monthly":900,"fee_demo":100,"duration":"1 hr","instructor":"Sunita Pal","seats_left":15},
      {"style":"Kathak","level":"Beginner","age_group":"Teens (13–17)","timing":"Mon/Wed 6pm-7pm","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Rakesh T.","seats_left":10},
    ]
  },

  # ── UTTAR PRADESH ────────────────────────────────────────────────────────
  {
    "name":"Lucknow Kathak Kendra","address":"Hazratganj","city":"Lucknow","state":"Uttar Pradesh",
    "phone":"9415789012","email":"kathak@lucknow.in","latitude":26.8467,"longitude":80.9462,
    "rating":4.8,"is_verified":True,
    "description":"Birthplace of Lucknow Gharana Kathak. Training under masters.",
    "image_url":"https://images.unsplash.com/photo-1518834107812-67b0b7c58434?w=800",
    "classes":[
      {"style":"Kathak","level":"All Levels","age_group":"Adults (18+)","timing":"Daily 6am-7am","fee_monthly":1800,"fee_demo":200,"duration":"1 hr","instructor":"Pt. Ramesh Lal","seats_left":6},
      {"style":"Kathak","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat/Sun 9am-10am","fee_monthly":1400,"fee_demo":150,"duration":"1 hr","instructor":"Kumari Seema","seats_left":10},
    ]
  },
  {
    "name":"Varanasi Nritya Sadan","address":"Lanka, Varanasi","city":"Varanasi","state":"Uttar Pradesh",
    "phone":"9450345678","email":"nritya@varanasi.in","latitude":25.3176,"longitude":82.9739,
    "rating":4.6,"is_verified":True,
    "description":"Ancient classical dance traditions in the spiritual city.",
    "image_url":"https://images.unsplash.com/photo-1547153760-18fc86324498?w=800",
    "classes":[
      {"style":"Bharatnatyam","level":"All Levels","age_group":"All Ages","timing":"Daily 5am-6am","fee_monthly":1400,"fee_demo":150,"duration":"1 hr","instructor":"Guru Ananda","seats_left":7},
      {"style":"Odissi","level":"Beginner","age_group":"Teens (13–17)","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1600,"fee_demo":200,"duration":"1 hr","instructor":"Swati Devi","seats_left":10},
    ]
  },
  {
    "name":"Agra Taj Dance Studio","address":"Sanjay Place, Agra","city":"Agra","state":"Uttar Pradesh",
    "phone":"9412345678","email":"dance@agrataj.in","latitude":27.1767,"longitude":78.0081,
    "rating":4.1,"is_verified":True,
    "description":"Kathak and Bollywood near the Taj Mahal.",
    "image_url":"https://images.unsplash.com/photo-1508807526345-15e9b5f4eaff?w=800",
    "classes":[
      {"style":"Kathak","level":"Beginner","age_group":"Kids (5–12)","timing":"Mon/Wed/Fri 4pm-5pm","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Neha Saxena","seats_left":11},
      {"style":"Bollywood","level":"All Levels","age_group":"Adults (18+)","timing":"Sat/Sun 6pm-7pm","fee_monthly":1400,"fee_demo":150,"duration":"1 hr","instructor":"Vivek Gupta","seats_left":9},
    ]
  },

  # ── ANDHRA PRADESH ───────────────────────────────────────────────────────
  {
    "name":"Visakhapatnam Dance Centre","address":"MVP Colony","city":"Visakhapatnam","state":"Andhra Pradesh",
    "phone":"9866543210","email":"dance@vizagcentre.in","latitude":17.6868,"longitude":83.2185,
    "rating":4.3,"is_verified":True,
    "description":"Kuchipudi and contemporary dance by the sea.",
    "image_url":"https://images.unsplash.com/photo-1508807526345-15e9b5f4eaff?w=800",
    "classes":[
      {"style":"Kuchipudi","level":"Beginner","age_group":"Kids (5–12)","timing":"Mon/Wed/Fri 6pm-7pm","fee_monthly":1300,"fee_demo":150,"duration":"1 hr","instructor":"Hema Kumari","seats_left":9},
      {"style":"Contemporary","level":"All Levels","age_group":"Adults (18+)","timing":"Sat/Sun 9am-10am","fee_monthly":1500,"fee_demo":200,"duration":"1 hr","instructor":"Vijay Krishna","seats_left":11},
    ]
  },
  {
    "name":"Vijayawada Nrithyalaya","address":"MG Road, Vijayawada","city":"Vijayawada","state":"Andhra Pradesh",
    "phone":"9848112233","email":"nrithyalaya@vijayawada.in","latitude":16.5062,"longitude":80.6480,
    "rating":4.2,"is_verified":True,
    "description":"Kuchipudi dance school at the heart of Andhra culture.",
    "image_url":"https://images.unsplash.com/photo-1524594152303-9fd13543fe6e?w=800",
    "classes":[
      {"style":"Kuchipudi","level":"All Levels","age_group":"All Ages","timing":"Tue/Thu/Sat 5pm-6pm","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Padma Valli","seats_left":10},
      {"style":"Folk Dance","level":"Beginner","age_group":"Kids (5–12)","timing":"Sun 9am-10am","fee_monthly":900,"fee_demo":100,"duration":"1 hr","instructor":"Lakshmi Rao","seats_left":14},
    ]
  },

  # ── KERALA ───────────────────────────────────────────────────────────────
  {
    "name":"Kochi Mohiniyattam Centre","address":"MG Road, Ernakulam","city":"Kochi","state":"Kerala",
    "phone":"9447123456","email":"mohini@kochi.in","latitude":9.9312,"longitude":76.2673,
    "rating":4.7,"is_verified":True,
    "description":"Mohiniyattam taught by masters — Kerala's own dance form.",
    "image_url":"https://images.unsplash.com/photo-1518834107812-67b0b7c58434?w=800",
    "classes":[
      {"style":"Mohiniyattam","level":"All Levels","age_group":"Adults (18+)","timing":"Daily 6am-7am","fee_monthly":1500,"fee_demo":200,"duration":"1 hr","instructor":"Radha Menon","seats_left":8},
      {"style":"Kathakali","level":"Beginner","age_group":"Teens (13–17)","timing":"Tue/Thu/Sat 5pm-7pm","fee_monthly":1800,"fee_demo":200,"duration":"2 hr","instructor":"Nair Krishnan","seats_left":6},
    ]
  },
  {
    "name":"Thiruvananthapuram Kalakshetra","address":"Kowdiar","city":"Thiruvananthapuram","state":"Kerala",
    "phone":"9447987654","email":"kalakshetra@tvm.in","latitude":8.5241,"longitude":76.9366,
    "rating":4.8,"is_verified":True,
    "description":"Government-aided centre for Kerala classical performing arts.",
    "image_url":"https://images.unsplash.com/photo-1547153760-18fc86324498?w=800",
    "classes":[
      {"style":"Mohiniyattam","level":"Intermediate","age_group":"Adults (18+)","timing":"Mon-Sat 7am-8am","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Leela Pillai","seats_left":5},
      {"style":"Thiruvathirakali","level":"All Levels","age_group":"All Ages","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1000,"fee_demo":100,"duration":"1 hr","instructor":"Geetha Nair","seats_left":10},
    ]
  },
  {
    "name":"Kozhikode Nritya Sangam","address":"Palayam, Kozhikode","city":"Kozhikode","state":"Kerala",
    "phone":"9447665544","email":"sangam@kozhikodedance.in","latitude":11.2588,"longitude":75.7804,
    "rating":4.3,"is_verified":False,
    "description":"Dance and theatre arts for students of all ages in Calicut.",
    "image_url":"https://images.unsplash.com/photo-1535525153412-5a42439a210d?w=800",
    "classes":[
      {"style":"Bharatnatyam","level":"Beginner","age_group":"Kids (5–12)","timing":"Mon/Wed/Fri 4pm-5pm","fee_monthly":1100,"fee_demo":100,"duration":"1 hr","instructor":"Sujatha P.","seats_left":12},
      {"style":"Folk Dance","level":"All Levels","age_group":"All Ages","timing":"Sat/Sun 9am-10am","fee_monthly":900,"fee_demo":100,"duration":"1 hr","instructor":"Babu N.","seats_left":15},
    ]
  },

  # ── ODISHA ───────────────────────────────────────────────────────────────
  {
    "name":"Bhubaneswar Odissi Kala","address":"Sahid Nagar","city":"Bhubaneswar","state":"Odisha",
    "phone":"9437123456","email":"odissi@bhubaneswar.in","latitude":20.2961,"longitude":85.8245,
    "rating":4.7,"is_verified":True,
    "description":"Classical Odissi training in the temple city of India.",
    "image_url":"https://images.unsplash.com/photo-1524594152303-9fd13543fe6e?w=800",
    "classes":[
      {"style":"Odissi","level":"All Levels","age_group":"Adults (18+)","timing":"Daily 6am-7am","fee_monthly":1400,"fee_demo":150,"duration":"1 hr","instructor":"Guru Madhavi","seats_left":7},
      {"style":"Odissi","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat/Sun 9am-10am","fee_monthly":1000,"fee_demo":100,"duration":"1 hr","instructor":"Prashant Das","seats_left":12},
    ]
  },

  # ── ASSAM ────────────────────────────────────────────────────────────────
  {
    "name":"Guwahati Sattriya Centre","address":"Fancy Bazar","city":"Guwahati","state":"Assam",
    "phone":"9435678901","email":"sattriya@guwahati.in","latitude":26.1445,"longitude":91.7362,
    "rating":4.4,"is_verified":True,
    "description":"Sattriya and Bihu folk dance traditions of Assam.",
    "image_url":"https://images.unsplash.com/photo-1535525153412-5a42439a210d?w=800",
    "classes":[
      {"style":"Sattriya","level":"All Levels","age_group":"Adults (18+)","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1100,"fee_demo":100,"duration":"1 hr","instructor":"Dipali Gogoi","seats_left":10},
      {"style":"Bihu Dance","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat/Sun 9am-10am","fee_monthly":900,"fee_demo":100,"duration":"1 hr","instructor":"Ranjit Borah","seats_left":15},
    ]
  },
  {
    "name":"Dibrugarh Nritya Academy","address":"AT Road, Dibrugarh","city":"Dibrugarh","state":"Assam",
    "phone":"9435112233","email":"nritya@dibrugarh.in","latitude":27.4728,"longitude":94.9120,
    "rating":3.9,"is_verified":False,
    "description":"Folk and contemporary dance in upper Assam.",
    "image_url":"https://images.unsplash.com/photo-1547153760-18fc86324498?w=800",
    "classes":[
      {"style":"Bihu Dance","level":"All Levels","age_group":"All Ages","timing":"Tue/Thu/Sat 4pm-5pm","fee_monthly":800,"fee_demo":100,"duration":"1 hr","instructor":"Mira Das","seats_left":18},
      {"style":"Folk Dance","level":"Beginner","age_group":"Teens (13–17)","timing":"Sun 10am-11am","fee_monthly":700,"fee_demo":100,"duration":"1 hr","instructor":"Pranjal H.","seats_left":15},
    ]
  },

  # ── MANIPUR ──────────────────────────────────────────────────────────────
  {
    "name":"Imphal Manipuri Nrithya","address":"Paona Bazar, Imphal","city":"Imphal","state":"Manipur",
    "phone":"9436001122","email":"manipuri@imphal.in","latitude":24.8170,"longitude":93.9368,
    "rating":4.6,"is_verified":True,
    "description":"Classical Manipuri dance — one of India's 8 classical forms.",
    "image_url":"https://images.unsplash.com/photo-1518834107812-67b0b7c58434?w=800",
    "classes":[
      {"style":"Manipuri","level":"All Levels","age_group":"All Ages","timing":"Daily 6am-7am","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Sharmila Devi","seats_left":8},
      {"style":"Manipuri","level":"Advanced","age_group":"Teens (13–17)","timing":"Tue/Thu/Sat 4pm-5:30pm","fee_monthly":1400,"fee_demo":200,"duration":"90 min","instructor":"Ibomcha Singh","seats_left":6},
    ]
  },

  # ── GOA ──────────────────────────────────────────────────────────────────
  {
    "name":"Goa Salsa & Fusion","address":"Calangute, North Goa","city":"Panaji","state":"Goa",
    "phone":"9822345678","email":"salsa@goafusion.in","latitude":15.4909,"longitude":73.8278,
    "rating":4.6,"is_verified":True,
    "description":"Beach-side Salsa, Bachata and Afro-fusion dance classes.",
    "image_url":"https://images.unsplash.com/photo-1545959570-a94084071b5d?w=800",
    "classes":[
      {"style":"Salsa","level":"All Levels","age_group":"Adults (18+)","timing":"Daily 7pm-8:30pm","fee_monthly":2500,"fee_demo":400,"duration":"90 min","instructor":"Miguel Costa","seats_left":8},
      {"style":"Bachata","level":"Beginner","age_group":"Adults (18+)","timing":"Fri/Sat 8pm-9pm","fee_monthly":2200,"fee_demo":300,"duration":"1 hr","instructor":"Sandra F.","seats_left":10},
    ]
  },

  # ── HIMACHAL PRADESH ─────────────────────────────────────────────────────
  {
    "name":"Shimla Mountain Dance","address":"The Mall Road","city":"Shimla","state":"Himachal Pradesh",
    "phone":"9816789012","email":"mountain@shimladance.in","latitude":31.1048,"longitude":77.1734,
    "rating":4.2,"is_verified":True,
    "description":"Contemporary and folk dance in the hills of Himachal.",
    "image_url":"https://images.unsplash.com/photo-1504609773096-104ff2c73ba4?w=800",
    "classes":[
      {"style":"Folk Dance","level":"All Levels","age_group":"All Ages","timing":"Tue/Thu/Sat 4pm-5pm","fee_monthly":1000,"fee_demo":100,"duration":"1 hr","instructor":"Seema Thakur","seats_left":12},
      {"style":"Contemporary","level":"Beginner","age_group":"Teens (13–17)","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1300,"fee_demo":150,"duration":"1 hr","instructor":"Ankur Verma","seats_left":8},
    ]
  },
  {
    "name":"Dharamshala Himalayan Arts","address":"McLeod Ganj, Dharamshala","city":"Dharamshala","state":"Himachal Pradesh",
    "phone":"9816234567","email":"himalayan@dharamshala.in","latitude":32.2190,"longitude":76.3234,
    "rating":4.4,"is_verified":True,
    "description":"Fusion of Indian classical and Tibetan folk dance traditions.",
    "image_url":"https://images.unsplash.com/photo-1535525153412-5a42439a210d?w=800",
    "classes":[
      {"style":"Folk Dance","level":"All Levels","age_group":"Adults (18+)","timing":"Mon/Wed/Fri 4pm-5pm","fee_monthly":1100,"fee_demo":100,"duration":"1 hr","instructor":"Tenzin N.","seats_left":10},
      {"style":"Contemporary","level":"Beginner","age_group":"All Ages","timing":"Sat/Sun 10am-11am","fee_monthly":1300,"fee_demo":150,"duration":"1 hr","instructor":"Priya H.","seats_left":12},
    ]
  },

  # ── UTTARAKHAND ──────────────────────────────────────────────────────────
  {
    "name":"Dehradun Dance Doon","address":"Rajpur Road, Dehradun","city":"Dehradun","state":"Uttarakhand",
    "phone":"9411234567","email":"doon@dehradundance.in","latitude":30.3165,"longitude":78.0322,
    "rating":4.3,"is_verified":True,
    "description":"Bollywood and classical dance in the Doon valley.",
    "image_url":"https://images.unsplash.com/photo-1524594152303-9fd13543fe6e?w=800",
    "classes":[
      {"style":"Bollywood","level":"Beginner","age_group":"Kids (5–12)","timing":"Mon/Wed/Fri 4pm-5pm","fee_monthly":1300,"fee_demo":150,"duration":"1 hr","instructor":"Rina Chauhan","seats_left":12},
      {"style":"Kathak","level":"All Levels","age_group":"Adults (18+)","timing":"Sat/Sun 9am-10am","fee_monthly":1500,"fee_demo":200,"duration":"1 hr","instructor":"Vinod Dobhal","seats_left":8},
    ]
  },
  {
    "name":"Rishikesh Yoga Dance Fusion","address":"Laxman Jhula, Rishikesh","city":"Rishikesh","state":"Uttarakhand",
    "phone":"9411998877","email":"fusion@rishikeshdance.in","latitude":30.1087,"longitude":78.2932,
    "rating":4.5,"is_verified":True,
    "description":"Unique fusion of yoga movement and classical Indian dance.",
    "image_url":"https://images.unsplash.com/photo-1545959570-a94084071b5d?w=800",
    "classes":[
      {"style":"Contemporary","level":"All Levels","age_group":"Adults (18+)","timing":"Daily 7am-8am","fee_monthly":1600,"fee_demo":200,"duration":"1 hr","instructor":"Ganga D.","seats_left":10},
      {"style":"Folk Dance","level":"Beginner","age_group":"All Ages","timing":"Fri/Sat 5pm-6pm","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Om Prakash","seats_left":12},
    ]
  },

  # ── JHARKHAND ────────────────────────────────────────────────────────────
  {
    "name":"Ranchi Tribal Dance Academy","address":"Doranda","city":"Ranchi","state":"Jharkhand",
    "phone":"9431234567","email":"tribal@ranchidance.in","latitude":23.3441,"longitude":85.3096,
    "rating":4.1,"is_verified":True,
    "description":"Santhali and Jharkhandi tribal dance forms preserved.",
    "image_url":"https://images.unsplash.com/photo-1547153760-18fc86324498?w=800",
    "classes":[
      {"style":"Folk Dance","level":"All Levels","age_group":"All Ages","timing":"Mon/Wed/Fri 4pm-5pm","fee_monthly":800,"fee_demo":100,"duration":"1 hr","instructor":"Ramu Oraon","seats_left":20},
      {"style":"Chhau","level":"Beginner","age_group":"Teens (13–17)","timing":"Sat/Sun 10am-12pm","fee_monthly":1000,"fee_demo":100,"duration":"2 hr","instructor":"Sushma Devi","seats_left":15},
    ]
  },

  # ── CHHATTISGARH ─────────────────────────────────────────────────────────
  {
    "name":"Raipur Nritya Kala Sangam","address":"Shankar Nagar, Raipur","city":"Raipur","state":"Chhattisgarh",
    "phone":"9425987654","email":"nritya@raipur.in","latitude":21.2514,"longitude":81.6296,
    "rating":4.0,"is_verified":True,
    "description":"Chhattisgarhi folk and classical dance in the new capital.",
    "image_url":"https://images.unsplash.com/photo-1518834107812-67b0b7c58434?w=800",
    "classes":[
      {"style":"Folk Dance","level":"All Levels","age_group":"All Ages","timing":"Tue/Thu/Sat 5pm-6pm","fee_monthly":900,"fee_demo":100,"duration":"1 hr","instructor":"Sunita Sahu","seats_left":16},
      {"style":"Kathak","level":"Beginner","age_group":"Adults (18+)","timing":"Mon/Wed/Fri 6pm-7pm","fee_monthly":1100,"fee_demo":100,"duration":"1 hr","instructor":"Ramesh Tiwari","seats_left":10},
    ]
  },

  # ── BIHAR ────────────────────────────────────────────────────────────────
  {
    "name":"Patna Dance Manch","address":"Boring Road, Patna","city":"Patna","state":"Bihar",
    "phone":"9431556677","email":"manch@patnadance.in","latitude":25.5941,"longitude":85.1376,
    "rating":4.1,"is_verified":True,
    "description":"Kathak, Chhau and folk dance in the historical city of Patna.",
    "image_url":"https://images.unsplash.com/photo-1508807526345-15e9b5f4eaff?w=800",
    "classes":[
      {"style":"Kathak","level":"All Levels","age_group":"Adults (18+)","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Usha Kumari","seats_left":9},
      {"style":"Chhau","level":"Beginner","age_group":"Teens (13–17)","timing":"Sat/Sun 9am-10am","fee_monthly":1000,"fee_demo":100,"duration":"1 hr","instructor":"Arun Sinha","seats_left":12},
    ]
  },

  # ── JAMMU & KASHMIR ──────────────────────────────────────────────────────
  {
    "name":"Jammu Classical Dance Centre","address":"Gandhi Nagar, Jammu","city":"Jammu","state":"Jammu & Kashmir",
    "phone":"9419001122","email":"classical@jammudance.in","latitude":32.7266,"longitude":74.8570,
    "rating":4.2,"is_verified":True,
    "description":"Dogri folk dance and Kathak in the gateway to Kashmir.",
    "image_url":"https://images.unsplash.com/photo-1524594152303-9fd13543fe6e?w=800",
    "classes":[
      {"style":"Folk Dance","level":"All Levels","age_group":"All Ages","timing":"Tue/Thu/Sat 4pm-5pm","fee_monthly":1100,"fee_demo":100,"duration":"1 hr","instructor":"Kavita Sharma","seats_left":12},
      {"style":"Kathak","level":"Beginner","age_group":"Kids (5–12)","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1300,"fee_demo":150,"duration":"1 hr","instructor":"Ravi Gupta","seats_left":9},
    ]
  },

  # ── MEGHALAYA ────────────────────────────────────────────────────────────
  {
    "name":"Shillong Dance Moves","address":"Police Bazar, Shillong","city":"Shillong","state":"Meghalaya",
    "phone":"9436112233","email":"moves@shillongdance.in","latitude":25.5788,"longitude":91.8933,
    "rating":4.3,"is_verified":True,
    "description":"Contemporary and Khasi folk dance in the Scotland of the East.",
    "image_url":"https://images.unsplash.com/photo-1545959570-a94084071b5d?w=800",
    "classes":[
      {"style":"Contemporary","level":"All Levels","age_group":"Teens (13–17)","timing":"Mon/Wed/Fri 5pm-6pm","fee_monthly":1200,"fee_demo":150,"duration":"1 hr","instructor":"Rita Marbaniang","seats_left":10},
      {"style":"Folk Dance","level":"Beginner","age_group":"All Ages","timing":"Sat/Sun 9am-10am","fee_monthly":900,"fee_demo":100,"duration":"1 hr","instructor":"Edwin Nongrum","seats_left":14},
    ]
  },

  # ── SIKKIM ───────────────────────────────────────────────────────────────
  {
    "name":"Gangtok Folk Arts Centre","address":"MG Marg, Gangtok","city":"Gangtok","state":"Sikkim",
    "phone":"9434001122","email":"folk@gangtokarts.in","latitude":27.3389,"longitude":88.6065,
    "rating":4.2,"is_verified":False,
    "description":"Sikkimese and Nepali folk dance forms in the Himalayan kingdom.",
    "image_url":"https://images.unsplash.com/photo-1535525153412-5a42439a210d?w=800",
    "classes":[
      {"style":"Folk Dance","level":"All Levels","age_group":"All Ages","timing":"Tue/Thu/Sat 3pm-4pm","fee_monthly":900,"fee_demo":100,"duration":"1 hr","instructor":"Karma Lepcha","seats_left":14},
      {"style":"Contemporary","level":"Beginner","age_group":"Teens (13–17)","timing":"Mon/Wed 5pm-6pm","fee_monthly":1100,"fee_demo":100,"duration":"1 hr","instructor":"Pratima Rai","seats_left":10},
    ]
  },

  # ── TRIPURA ──────────────────────────────────────────────────────────────
  {
    "name":"Agartala Nritya Kendra","address":"HGB Road, Agartala","city":"Agartala","state":"Tripura",
    "phone":"9436334455","email":"nritya@agartala.in","latitude":23.8315,"longitude":91.2868,
    "rating":4.0,"is_verified":True,
    "description":"Tripuri folk dance and classical forms in northeast India.",
    "image_url":"https://images.unsplash.com/photo-1518834107812-67b0b7c58434?w=800",
    "classes":[
      {"style":"Folk Dance","level":"All Levels","age_group":"All Ages","timing":"Mon/Wed/Fri 4pm-5pm","fee_monthly":800,"fee_demo":100,"duration":"1 hr","instructor":"Sangita Debbarma","seats_left":16},
      {"style":"Bharatnatyam","level":"Beginner","age_group":"Kids (5–12)","timing":"Sat/Sun 9am-10am","fee_monthly":1000,"fee_demo":100,"duration":"1 hr","instructor":"Priya Das","seats_left":12},
    ]
  },
]


def run():
    with app.app_context():
        db.create_all()
        DanceClass.query.delete()
        Academy.query.delete()
        db.session.commit()

        for data in ACADEMIES:
            classes_data = data.pop('classes', [])
            academy = Academy(**data)
            db.session.add(academy)
            db.session.flush()
            for c in classes_data:
                db.session.add(DanceClass(academy_id=academy.id, **c))

        db.session.commit()
        print(f"✅ Seeded {len(ACADEMIES)} academies with age groups across India!")


if __name__ == '__main__':
    run()