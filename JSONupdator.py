import pandas as pd
import json
import os
import random
import string
from sample_j import SAMPLE
# from sample_j_original import SAMPLE_CORRECT

# Load Excel or CSV file

    # df = pd.read_excel("C:/Users/pshewale/OneDrive - Omniscient Software Pvt. Ltd/Firestart 1/python/brain teaser/Remittances/IMPS_requirement/JSON updator/mapping_excel _210425.xlsx")  # Replace "file.xlsx" with the actual file path
    
     # Replace "file.xlsx" with the actual file path

# print("File is empty. Please check the file content.")


# df = pd.read_excel("C:\Users\pshewale\OneDrive - Omniscient Software Pvt. Ltd\Firestart 1\python\brain teaser\Remittances\IMPS_requirement\JSON updator\mapping_excel _210425.xlsx")  # Replace "file.xlsx" with the actual file path
# Output folder
# output_dir = "output_jsons"
# os.makedirs(output_dir, exist_ok=True)
# name = df["Notification Type/File name"].str.lower()
# Iterate through each row

passed_files = []
failed_files = []

YourExcelDir="C:/Users/pshewale/Downloads/mapping_excel _210425.xlsx"
YourDestinationDir="C:/Users/pshewale/OneDrive - Omniscient Software Pvt. Ltd/Documents/new"

CREDIT_KEYWORDS = ["NEFT_CREDIT", "NEFT_CREDIT_VRN", "RTGS_CREDIT", "RTGS_CREDIT_VRN", "BOOK_TRANSFER_CREDIT", "BOOK_TRANSFER_CREDIT_VRN", "IMPS_CREDIT", "IMPS_CREDIT_VRN", "RTP_BOOK_TRANSFER_CREDIT", "RTP_BOOK_TRANSFER_CREDIT_VRN"]
DEBIT_KEYWORDS = ["NEFT_PAYROLL", "NEFT_DEBIT", "NEFT_RETURN", "NEFT_REJECT", "RTGS_DEBIT", "RTGS_RETURN", "RTGS_REJECT", "BOOK_TRANSFER_DEBIT", "IMPS_DEBIT", "IMPS_REJECTED","IMPS_CREDIT_RETURN","IMPS_RETURN", "RTP_BOOK_TRANSFER_DEBIT", "IMPS_DEBIT_SALA", "IMPS_DEBIT_DMCT"]
def read_file(file):
    try:
        df = pd.read_excel(YourExcelDir, sheet_name="Sheet1", engine='openpyxl')  
        df = df.fillna("")  
        return df
    except pd.errors.EmptyDataError:
        print("File is empty. Please check the file content.")
        exit()
    
def get_file_name(filename):
    df=read_file(filename)
    df["Notification Type/File name"] = df["Notification Type/File name"].astype(str)
    for _, row in df.iterrows():
        filename = row["Notification Type/File name"]
        print("filename in read_right_file:", filename)
        acct= "111789006"
        # acct= "5622415513"
        # acct= ""

        # normalized_filename = filename.replace(" ", "_").upper()
        # if not normalized_filename.isalnum():
        #     print(f"⚠️ Skipping file: {filename} — contains spaces or special characters.")
        #     break

        json_data = update_json(row, filename, acct)
        if json_data:
            if json_data:
                create_json_file(json_data, filename)
                passed_files.append(filename)
            else:
                print(f"⚠️ Skipping file: {filename} — no matching keyword found.")
                failed_files.append(filename)
        else:
            print(f"⚠️ Skipping file: {filename} — no matching keyword found.")
        # Initialize default values
      
        # Check if the filename contains the specified keywords
def update_json(row, filename, acct):
        
        update_json = SAMPLE.copy()
        print(f"filename :", filename, row)
        # Check if the file name has spaces replaced with underscores
        filename=filename.replace(" ", "_").upper().replace("\u00a0", "_").strip()
        print("Cleaned filename:", filename)
        print("VRN" in filename)
        if any(keyword in filename for keyword in CREDIT_KEYWORDS):
            print("is if is working")
            
            if "VRN" in filename:
                print("VRN value is present in", filename)
                update_json["eventMessage"]["beneficiary"]["partyId"][0]["schemeName"] = "VIRTUAL_REMITTANCE_NUMBER"
                # update_json["eventMessage"]["beneficiary"]["partyId"][0]["schemeName"] = row.get("schemeName", "")
            else:
                update_json["eventMessage"]["beneficiary"]["partyId"][0]["schemeName"] = ""
            update_json["eventMessage"]["beneficiary"]["partyId"][0]["idDomain"] = "ACID"
            update_json["eventMessage"]["beneficiary"]["partyId"][0]["AccountType"] = "DDA"
            update_json["eventMessage"]["beneficiary"]["partyId"][0]["id"] = acct
            common(filename,row,update_json)
            return update_json

        elif any(keyword in filename for keyword in DEBIT_KEYWORDS):
            print("is elif is working")
            update_json["eventMessage"]["orderingCustomer"]["partyId"][0]["idDomain"] = "ACID"
            update_json["eventMessage"]["orderingCustomer"]["partyId"][0]["AccountType"] = "DDA"
            update_json["eventMessage"]["orderingCustomer"]["partyId"][0]["id"] = acct
            # update_json["eventMessage"]["orderingCustomer"]["partyId"][0]["id"] = "111789006"
            
            common(filename,row,update_json)
            # update_json["eventMessage"]["beneficiary"]["partyId"][0]["id"] = acct
            return update_json
        else:
            print("nothing found")
def common(filename,row,update_json):
    ref3 = ''.join(random.choices(string.ascii_uppercase, k=4)) + \
       ''.join(random.choices(string.digits, k=5))
    ref = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    ref2 = ''.join(random.choices(string.digits, k=6))
    update_json["eventMessage"]["transactionRef"] = ref
    update_json["eventMessage"]["customerRef"] = ref2
    update_json["p3Id"] = ref3
    update_json["eventMessage"]["paymentType"] = row.get("paymentType", "")
    update_json["eventMessage"]["tranType"] = row.get("tranType", "")
    update_json["eventMessage"]["paymentSubType"] = row.get("paymentSubType", "")
        # field to strip whitespace using 
    update_json["eventMessage"]["clearingChannelDomain"] = row.get("clearingChannelDomain", "").strip() or ""
    update_json["eventMessage"]["gpsOpsStatusText"] = row.get("gpsOpsStatusText", "") or ""
    update_json["eventMessage"]["paymentStatus"] = row.get("paymentStatus", "") or ""
    
    
def create_json_file(json_data, filename):
    try:
        if not json_data or len(json.dumps(json_data)) <= 1:
            raise ValueError("JSON data is empty or invalid")
        output_dir = "C:/Users/pshewale/OneDrive - Omniscient Software Pvt. Ltd/Documents/new"
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, f"{filename}.json"), "w") as f:
            json.dump(json_data, f, indent=2)
        print("✅ JSON files generated!")
    except Exception as e:
        print(f"Error writing JSON file for {filename}: {e}")
        print("❌ Error writing JSON files generated!")
        # continue                    


# main()
if __name__ == "__main__":
    # Read the file and process it
    filename = YourDestinationDir
    get_file_name(filename.upper().replace(" ", "_"))
    print("Passed files:", [file.replace("\u00a0", "_").replace(" ", "_") for file in passed_files])
    print("Failed files:", [file.replace("\u00a0", "_").replace(" ", "_") for file in failed_files])

