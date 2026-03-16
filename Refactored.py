import pandas as pd
import os
import json
import random
import string

# Define a sample base JSON structure

from sample_j import SAMPLE
# Define keyword lists
CREDIT_KEYWORDS = [
    "neft_credit", "neft_credit_vrn", "rtgs_credit", "rtgs_credit_vrn",
    "book_transfer_credit", "book_transfer_credit_vrn",
    "imps_credit", "imps_credit_vrn", "imps_credit_return",
    "rtp_book_transfer_credit", "rtp_book_transfer_credit_vrn"
]

DEBIT_KEYWORDS = [
    "neft_payroll", "neft_debit", "neft_return", "neft_reject",
    "rtgs_debit", "rtgs_return", "rtgs_reject",
    "book_transfer_debit", "imps_debit", "imps_rejected", "imps_return",
    "rtp_book_transfer_debit"
]

# Read Excel
def read_file(file):
    try:
        df = pd.read_excel(file)
        df = df.fillna("")
        return df
    except pd.errors.EmptyDataError:
        print("File is empty. Please check the file content.")
        exit()

# Main controller
def get_file_name(filename):
    df = read_file(filename)
    df["Notification Type/File name"] = df["Notification Type/File name"].astype(str)
    acct = "111789006"

    for _, row in df.iterrows():
        file_title = row["Notification Type/File name"]
        print("📁 Processing:", file_title)

        json_data = update_json(row, file_title, acct)
        if json_data:
            create_json_file(json_data, file_title)
        else:
            print(f"⚠️ Skipping file: {file_title} — no matching keyword found.")

# Update the JSON based on row
def update_json(row, filename, acct):
    update_json = SAMPLE.copy()

    file_lower = filename.lower()

    if any(keyword in file_lower for keyword in CREDIT_KEYWORDS):
        update_json["eventMessage"]["beneficiary"]["partyId"][0]["schemeName"] = (
            "VIRTUAL_REMITTANCE_NUMBER" if "vrn" in file_lower else ""
        )
        update_json["eventMessage"]["beneficiary"]["partyId"][0]["idDomain"] = "ACID"
        update_json["eventMessage"]["beneficiary"]["partyId"][0]["AccountType"] = "DDA"
        update_json["eventMessage"]["beneficiary"]["partyId"][0]["id"] = acct
        common(row, update_json)
        return update_json

    elif any(keyword in file_lower for keyword in DEBIT_KEYWORDS):
        update_json["eventMessage"]["orderingCustomer"]["partyId"][0]["idDomain"] = "ACID"
        update_json["eventMessage"]["orderingCustomer"]["partyId"][0]["AccountType"] = "DDA"
        update_json["eventMessage"]["orderingCustomer"]["partyId"][0]["id"] = acct
        update_json["eventMessage"]["transactionRef"] = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
        common(row, update_json)
        return update_json

    return None

# Common fields
def common(row, update_json):
    update_json["eventMessage"]["paymentType"] = row.get("paymentType", "")
    update_json["eventMessage"]["tranType"] = row.get("tranType", "")
    update_json["eventMessage"]["paymentSubType"] = row.get("paymentSubType", "")
    update_json["eventMessage"]["clearingChannelDomain"] = row.get("clearingChannelDomain", "").strip()
    update_json["eventMessage"]["gpsOpsStatusText"] = row.get("gpsOpsStatusText", "")
    update_json["eventMessage"]["paymentStatus"] = row.get("paymentStatus", "")

# Write output JSON file
def create_json_file(json_data, filename):
    try:
        output_dir = "C:/Users/pshewale/OneDrive - Omniscient Software Pvt. Ltd/Documents/new"
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, f"{filename}.json"), "w") as f:
            json.dump(json_data, f, indent=2)
        print(f"✅ JSON file created: {filename}.json")
    except Exception as e:
        print(f"❌ Error writing JSON for {filename}: {e}")

# Entry point
file_path = "C:/Users/pshewale/Downloads/mapping_excel _210425.xlsx"
get_file_name(file_path)
