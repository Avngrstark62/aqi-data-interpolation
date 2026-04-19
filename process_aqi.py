import pandas as pd
import os
import glob

CSV_TO_STATION = {
    "del-alipur-dpcc-2024-25.csv": "Alipur, Delhi - DPCC",
    "del-anand-vihar-dpcc-2024-25.csv": "Anand Vihar, Delhi - DPCC",
    "del-ashok-vihar-dpcc-2024-25.csv": "Ashok Vihar, Delhi - DPCC",
    "del-aya-nagar-imd-2024-25.csv": "Aya Nagar, Delhi - IMD",
    "del-bawana-dpcc-2024-25.csv": "Bawana, Delhi - DPCC",
    "del-burari-crossing-imd-2024-25.csv": "Burari Crossing, Delhi - IMD",
    "del-chandni-chowk-iitm-2024-25.csv": "Chandni Chowk, Delhi - IITM",
    "del-crri-mathura-road-imd-2024-25.csv": "CRRI Mathura Road, Delhi - IMD",
    "del-dr-2024-25.csv": "Dr. Karni Singh Shooting Range, Delhi - DPCC",
    "del-dtu-cpcb-2024-25.csv": "DTU, Delhi - CPCB",
    "del-dwarka-sector-8-dpcc-2024-25.csv": "Dwarka-Sector 8, Delhi - DPCC ",
    "del-igi-airport-t3-imd-2024-25.csv": "IGI Airport (T3), Delhi - IMD",
    "del-ihbas-cpcb-2024-25.csv": "IHBAS, Dilshad Garden, Delhi - CPCB",
    "del-ito-cpcb-2024-25.csv": "ITO, Delhi - CPCB",
    "del-jahangirpuri-dpcc-2024-25.csv": "Jahangirpuri, Delhi - DPCC",
    "del-jawaharlal-nehru-stadium-dpcc-2024-25.csv": "Jawaharlal Nehru Stadium, Delhi - DPCC",
    "del-lodhi-road-iitm-2024-25.csv": "Lodhi Road, Delhi - IMD",
    "del-lodhi-road-imd-2024-25.csv": "Lodhi Road, Delhi - IMD",
    "del-major-dhyan-chand-national-stadium-dpcc-2024-25.csv": "Major Dhyan Chand National Stadium, Delhi - DPCC",
    "del-mandir-marg-dpcc-2024-25.csv": "Mandir Marg, Delhi - DPCC",
    "del-mundka-dpcc-2024-25.csv": "Mundka, Delhi - DPCC",
    "del-najafgarh-dpcc-2024-25.csv": "Najafgarh, Delhi - DPCC",
    "del-narela-dpcc-2024-25.csv": "Narela, Delhi - DPCC",
    "del-nehru-nagar-dpcc-2024-25.csv": "Nehru Nagar, Delhi - DPCC",
    "del-north-campus-imd-2024-25.csv": "North Campus, DU, Delhi - IMD",
    "del-nsit-dwarka-cpcb-2024-25.csv": "NSIT Dwarka, Delhi - CPCB",
    "del-okhla-phase-2-dpcc-2024-25.csv": "Okhla Phase-2, Delhi - DPCC",
    "del-patparganj-dpcc-2024-25.csv": "Patparganj, Delhi - DPCC",
    "del-punjabi-bagh-dpcc-2024-25.csv": "Punjabi Bagh, Delhi - DPCC",
    "del-pusa-dpcc-2024-25.csv": "Pusa, Delhi - DPCC",
    "del-pusa-imd-2024-25.csv": "Pusa, Delhi - IMD",
    "del-r-k-puram-dpcc-2024-25.csv": "R K Puram, Delhi - DPCC",
    "del-rohini-dpcc-2024-25.csv": "Rohini, Delhi - DPCC",
    "del-shadipur-cpcb-2024-25.csv": "Shadipur, Delhi - CPCB",
    "del-sirifort-cpcb-2024-25.csv": "Sirifort, Delhi - CPCB",
    "del-sonia-vihar-dpcc-2024-25.csv": "Sonia Vihar, Delhi - DPCC",
    "del-sri-aurobindo-marg-dpcc-2024-25.csv": "Sri Aurobindo Marg, Delhi - DPCC",
    "del-vivek-vihar-dpcc-2024-25.csv": "Vivek Vihar, Delhi - DPCC",
    "del-wazirpur-dpcc-2024-25.csv": "Wazirpur, Delhi - DPCC",
}

def process_aqi(csv_path, aqi_source='real_time_aqi_data_india.csv', output_dir='data'):
    filename = os.path.basename(csv_path)
    station_name = CSV_TO_STATION.get(filename)
    
    df = pd.read_csv(csv_path)
    aqi_df = pd.read_csv(aqi_source)
    
    print(f"Looking for station: {station_name}")
    station_data = aqi_df[aqi_df['station'] == station_name].iloc[0]
    latitude = station_data['latitude']
    longitude = station_data['longitude']
    
    df['Timestamp'] = pd.to_datetime(df['Timestamp'])
    df = df[(df['Timestamp'] >= '2024-01-01') & (df['Timestamp'] <= '2024-04-30')]
    
    result = df[['Timestamp', 'PM2.5 (µg/m³)']].copy()
    result['latitude'] = latitude
    result['longitude'] = longitude
    
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, filename)
    
    result.to_csv(output_path, index=False)
    return output_path

if __name__ == '__main__':
    aqi_data_dir = 'aqi-data'
    csv_files = glob.glob(os.path.join(aqi_data_dir, '*.csv'))
    
    for csv_file in csv_files:
        output_path = process_aqi(csv_file)
        print(f"Processed: {output_path}")

    print("All files processed successfully.")
