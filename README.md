Linux's system authentication logs are noisy and are tedious to sift through, making manual searches for key login information inefficient.
This python script optimizes log parsing by isolating failed SSH login attempts and uses sets to prevent duplication of IPs of possibly malicious networks. The script then automates gathering of information by surveying an external API to reference possible indicators of compromise with real time geolocation and ISP data.  

Tags:
-Log Parsing
-Optimization
-API Threat Integration
-Structured Reports
