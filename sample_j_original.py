
import json

SAMPLE=json.loads("""
{
	"messageId": "2326cb80-990a-4cfb-add5-4b89c958c7bb",
	"messageType": "EVENT",
	"sendingAppId": "GPS",
	"sendTimeStamp": 1705409199288,
	"resendIndicator": false,
	"p3Id": "12346578901",
	"msgUniqueId": "12346578901",
	"eventMessage": {
		"sourceFeed": "GXP",
		"sourceSystem": "P3_GRAPHITE",
		"paymentSender": "GACH",
		"eventDateTime": 1705408896076,
		"paymentStatus": "COMPLETED",
		"paymentSubStatus": "COMPLTD",
		"gpsState": "Completed",
		"gpsSubState": "InstructionCompleted",
		"versionId": 17,
		"clientStatusRef": 201,
		"statusCode": "Completed",
		"statusText": "InstructionCompleted",
		"subStatusText": "InstructionCompleted",
		"forwardingAppId": "",
		"receiver": "ABIN7878780",
		"msgFormatType": "PROPRIETARY",
		"exception": [
			{
				"category": "REPAIR",
				"value": "EC062",
				"text": "Clearing Reject",
				"timestamp": "2023-10-17T14:34:27.002+0000",
				"additionalInformation": [],
				"jpmcInternalReasonCode": "",
				"jpmcInternalReasonDescription": "",
				"localReasonCode": "",
				"localReasonDescription": ""
			},
			{
				"category": "CANCEL",
				"value": "FF01",
				"text": "File Format incomplete or invalid",
				"timestamp": "2023-10-17T14:34:27.002+0000",
				"additionalInformation": [],
				"jpmcInternalReasonCode": "",
				"jpmcInternalReasonDescription": "",
				"localReasonCode": "",
				"localReasonDescription": ""
			},
			{
				"category": "RETURN",
				"value": "",
				"text": "",
				"timestamp": "2023-10-17T14:34:27.002+0000",
				"additionalInformation": [],
				"jpmcInternalReasonCode": "",
				"jpmcInternalReasonDescription": "",
				"localReasonCode": "FF01",
				"localReasonDescription": "File Format incomplete or invalid"
			}
		],
		"paymentValueInd": "L",
		"initiationDate": 1705408863219,
		"createDateTime": 1705408877945,
		"txnProcDate": "2024-01-16",
		"txnValueDate": "2024-12-30",
		"msgUuid": "12346578901",
		"procesingBranchId": "648",
		"procesingDept": "",
		"originatingDept": "",
		"payDepInd": "P",
		"stpIndicator": "STP",
		"doddFrankFlag": "",
		"doddFrankRemitId": "",
		"templateId": "",
		"reqExeDate": "2024-01-15",
		"txnAmountCcy": "INR",
		"txnAmount": 565656.0,
		"creditFacilityType": "",
		"timeIndication": [],
		"priority": "",
		"serviceLevel": "NURG",
		"paymentType": "RRCT",
		"tranType": "DMCT",
		"instructedCcy": "INR",
		"instructedAmount": 565656.0,
		"debitCcy": "INR",
		"debitAmount": 565656.0,
		"debitAccountId": "1000000001",
		"creditCcy": "INR",
		"creditAmount": 565656.0,
		"creditAccountId": "1079600029",
		"baseCcy": "USD",
		"baseAmount": 7718.52916,
		"senderId": "CHAS0INBX01",
		"orderingCustomer": {
			"partyId": [
				{
					"idName": "",
					"idDomain": "ACID",
					"idCategory": "OTHR",
					"AccountType": "DDA",
					"AccountCcy": "",
					"id": "1000000001",
					"schemeName": "",
					"issuer": "",
					"schemeNameFormat": ""
				}
			],
			"name": "JPMC Account A",
			"vamEntityName": "",
			"llName": "",
			"tranLlName": "",
			"address": {
				"AdrLine": [
					"AAA, RRR",
					"CCC"
				],
				"llAdrLine": [],
				"tranLlAdrLine": [],
				"Country": "",
				"llCountry": "",
				"tranLlCountry": ""
			},
			"placeOfBirth": "",
			"dateOfBirth": "",
			"countryOfResidence": "",
			"structuredAddress": {
				"buildingName": "",
				"cityName": "SampleTownName",
				"streetName": "",
				"buildingNbr": "",
				"countrySubDivisionName": "HR",
				"postalCode": "445566",
				"country": "IN",
				"departmentName": "",
				"subDepartmentName": "",
				"addrType": "",
				"townName": "SampleTownName",
				"townLocationName": "",
				"districtName": "",
				"postBox": "",
				"floor": "",
				"room": ""
			}
		},
		"byOrderOf": {
			"partyId": [],
			"name": "",
			"llName": "",
			"tranLlName": "",
			"placeOfBirth": "",
			"dateOfBirth": "",
			"countryOfResidence": ""
		},
		"orderingBank": {
			"partyId": [
				{
					"idName": "",
					"idDomain": "FIID",
					"idCategory": "SWF",
					"AccountType": "",
					"AccountCcy": "",
					"id": "CHASINBX",
					"schemeName": "",
					"issuer": "",
					"schemeNameFormat": ""
				},
				{
					"idName": "",
					"idDomain": "FIID",
					"idCategory": "NCLC",
					"AccountType": "",
					"AccountCcy": "",
					"id": "CHAS0INBX02",
					"schemeName": "IN_IMPS",
					"issuer": "",
					"schemeNameFormat": ""
				}
			],
			"name": "BANK BRANCH",
			"llName": "",
			"tranLlName": "",
			"placeOfBirth": "",
			"dateOfBirth": "",
			"countryOfResidence": "",
			"structuredAddress": {
				"buildingName": "",
				"cityName": "",
				"streetName": "",
				"buildingNbr": "",
				"countrySubDivisionName": "",
				"postalCode": "",
				"country": "IN",
				"departmentName": "",
				"subDepartmentName": "",
				"addrType": "",
				"townName": "",
				"townLocationName": "",
				"districtName": "",
				"postBox": "",
				"floor": "",
				"room": ""
			}
		},
		"beneficiaryBank": {
			"partyId": [
				{
					"idName": "",
					"idDomain": "FIID",
					"idCategory": "NCLC",
					"AccountType": "",
					"AccountCcy": "",
					"id": "ABIN7878780",
					"schemeName": "IN_IMPS",
					"issuer": "",
					"schemeNameFormat": ""
				}
			],
			"name": "BANK OF XYZ",
			"llName": "",
			"tranLlName": "",
			"placeOfBirth": "",
			"dateOfBirth": "",
			"countryOfResidence": "",
			"structuredAddress": {
				"buildingName": "",
				"cityName": "",
				"streetName": "",
				"buildingNbr": "",
				"countrySubDivisionName": "",
				"postalCode": "",
				"country": "IN",
				"departmentName": "",
				"subDepartmentName": "",
				"addrType": "",
				"townName": "",
				"townLocationName": "",
				"districtName": "",
				"postBox": "",
				"floor": "",
				"room": ""
			}
		},
		"beneficiary": {
			"partyId": [
				{
					"idName": "",
					"idDomain": "ACID",
					"idCategory": "OTHR",
					"AccountType": "DDA",
					"AccountCcy": "",
					"id": "2000000002",
					"schemeName": "",
					"issuer": "",
					"schemeNameFormat": ""
				}
			],
			"name": "JPMC Account B",
			"vamEntityName": "",
			"llName": "",
			"tranLlName": "",
			"address": {
				"AdrLine": [
					"XXX",
					"ZZZ343434"
				],
				"llAdrLine": [],
				"tranLlAdrLine": [],
				"Country": "",
				"llCountry": "",
				"tranLlCountry": ""
			},
			"placeOfBirth": "",
			"dateOfBirth": "",
			"countryOfResidence": "IN",
			"structuredAddress": {
				"buildingName": "",
				"cityName": "",
				"streetName": "",
				"buildingNbr": "",
				"countrySubDivisionName": "",
				"postalCode": "",
				"country": "IN",
				"departmentName": "",
				"subDepartmentName": "",
				"addrType": "",
				"townName": "",
				"townLocationName": "",
				"districtName": "",
				"postBox": "",
				"floor": "",
				"room": ""
			}
		},
		"instructingAgent": {
			"partyId": [
				{
					"idName": "",
					"idDomain": "FIID",
					"idCategory": "NCLC",
					"AccountType": "",
					"AccountCcy": "",
					"id": "CHAS0INBX01",
					"schemeName": "IN_IMPS",
					"issuer": "",
					"schemeNameFormat": ""
				}
			],
			"name": "",
			"llName": "",
			"tranLlName": "",
			"placeOfBirth": "",
			"dateOfBirth": "",
			"countryOfResidence": ""
		},
		"ultimateBeneficiary": {
			"partyId": [],
			"name": "",
			"llName": "",
			"tranLlName": "",
			"placeOfBirth": "",
			"dateOfBirth": "",
			"countryOfResidence": ""
		},
		"initiatingParty": {
			"partyId": [
				{
					"idName": "",
					"idDomain": "ORGID",
					"idCategory": "PRPY",
					"AccountType": "",
					"AccountCcy": "",
					"id": "ABCINDIA",
					"schemeName": "CLIENTID",
					"issuer": "",
					"schemeNameFormat": ""
				}
			],
			"name": "",
			"llName": "",
			"tranLlName": "",
			"placeOfBirth": "",
			"countryOfResidence": "",
			"dateOfBirth": ""
		},
		"client": {
			"partyId": [
				{
					"idName": "",
					"idDomain": "ACID",
					"idCategory": "OTHR",
					"AccountType": "DDA",
					"AccountCcy": "",
					"id": "1000000001",
					"schemeName": "",
					"issuer": "",
					"schemeNameFormat": ""
				}
			],
			"name": "JPMC Account A",
			"llName": "",
			"tranLlName": "",
			"address": {
				"AdrLine": [
					"AAAAA, BBBBBB",
					"CCCC"
				],
				"llAdrLine": [],
				"tranLlAdrLine": [],
				"Country": "",
				"llCountry": "",
				"tranLlCountry": ""
			},
			"placeOfBirth": "",
			"dateOfBirth": "",
			"countryOfResidence": "",
			"structuredAddress": {
				"buildingName": "",
				"cityName": "SampleTownName",
				"streetName": "",
				"buildingNbr": "",
				"countrySubDivisionName": "HR",
				"postalCode": "222222",
				"country": "IN",
				"departmentName": "",
				"subDepartmentName": "",
				"addrType": "",
				"townName": "SampleTownName",
				"townLocationName": "",
				"districtName": "",
				"postBox": "",
				"floor": "",
				"room": ""
			}
		},
		"OriginalPaymentInformationDetails": {
			"returnReason": "Return Reason",
			"rejectReason": "Reject Reason"
		},
		"instructionForNextAgent": [],
		"processingBranchBIC": "CHASINBX",
		"purposeOfPayment": "OTHR",
		"paymentDetails": [
			"PPC SUPP"
		],
		"llPaymentDetails": [],
		"tranlLlPaymentDetails": [],
		"bankToBankInfo": [],
		"llBankToBankInfo": [],
		"tranlLBankToBankInfo": [],
		"regulatoryReporting": [],
		"regulatoryReporting2": [],
		"sendersRef": "343434343",
		"customerRef": "12346578901002",
		"transactionRef": "12346578901",
		"globalUID": "12346578901",
		"charge": [],
		"instructionCodes": [
			{
				"instructionCode": "",
				"additionalInfo": ""
			}
		],
		"AssociatedTransaction": [],
		"relatedReference": "",
		"settlement": {
			"SettlementMethod": "",
			"acctgEntry": [
				{
					"priorityClientFlag": "",
					"crDrIndicator": "DR",
					"account": {
						"type": "DDA",
						"id": "1000000001",
						"name": "",
						"mailingName1": "",
						"mailingName2": "",
						"llMailingName1": "",
						"llMailingName2": "",
						"reportingUnit": "",
						"globalBillingIndicator": "Y",
						"costCenter": "",
						"customerUCN": "",
						"customerECI": ""
					},
					"branchId": "648",
					"sapLegalEntity": "1234",
					"bicOrAba": "CHASINBX",
					"ccy": "INR",
					"amount": 565656.0,
					"bookingDate": "2024-01-16",
					"valueDate": "2024-12-30",
					"postingType": "DRPRIN",
					"postingRole": "CLIENT",
					"reference": "12346578901134DXXHYCS6D",
					"accountORGNumber": "",
					"customerNumber": "9876544333",
					"reportingUnit": "",
					"businessUnit": "",
					"postingStatus": "SENT",
					"notifiedTimestamp": 1705408881114,
					"virtualAccount": ""
				},
				{
					"priorityClientFlag": "",
					"crDrIndicator": "DR",
					"account": {
						"type": "GL",
						"id": "1878800474",
						"name": "",
						"mailingName1": "",
						"mailingName2": "",
						"llMailingName1": "",
						"llMailingName2": "",
						"reportingUnit": "",
						"globalBillingIndicator": "",
						"costCenter": "",
						"customerUCN": "",
						"customerECI": ""
					},
					"branchId": "648",
					"sapLegalEntity": "3724",
					"bicOrAba": "CHASINBX",
					"ccy": "INR",
					"amount": 565656.0,
					"bookingDate": "2024-01-16",
					"valueDate": "2024-01-16",
					"postingType": "BRIDGE",
					"postingRole": "OTHR",
					"reference": "12346578901134W8R1BLBQ1",
					"accountORGNumber": "",
					"customerNumber": "",
					"reportingUnit": "",
					"businessUnit": "310539",
					"postingStatus": "SENT",
					"notifiedTimestamp": 1705408887759,
					"virtualAccount": ""
				},
				{
					"priorityClientFlag": "",
					"crDrIndicator": "CR",
					"account": {
						"type": "GL",
						"id": "1878800474",
						"name": "",
						"mailingName1": "",
						"mailingName2": "",
						"llMailingName1": "",
						"llMailingName2": "",
						"reportingUnit": "",
						"globalBillingIndicator": "",
						"costCenter": "",
						"customerUCN": "",
						"customerECI": ""
					},
					"branchId": "648",
					"sapLegalEntity": "1234",
					"bicOrAba": "CHASINBX",
					"ccy": "INR",
					"amount": 565656.0,
					"bookingDate": "2024-01-16",
					"valueDate": "2024-01-16",
					"postingType": "BRIDGE",
					"postingRole": "OTHR",
					"reference": "12346578901134W8R1BLBQ2",
					"accountORGNumber": "",
					"customerNumber": "",
					"reportingUnit": "",
					"businessUnit": "310540",
					"postingStatus": "SENT",
					"notifiedTimestamp": 1705408887756,
					"virtualAccount": ""
				},
				{
					"priorityClientFlag": "",
					"crDrIndicator": "CR",
					"account": {
						"type": "NOST",
						"id": "1079600029",
						"name": "",
						"mailingName1": "",
						"mailingName2": "",
						"llMailingName1": "",
						"llMailingName2": "",
						"reportingUnit": "",
						"globalBillingIndicator": "",
						"costCenter": "",
						"customerUCN": "",
						"customerECI": ""
					},
					"branchId": "648",
					"sapLegalEntity": "3724",
					"bicOrAba": "CHASINBX",
					"ccy": "INR",
					"amount": 565656.0,
					"bookingDate": "2024-01-16",
					"valueDate": "2024-01-16",
					"postingType": "CRPRIN",
					"postingRole": "CLEARING",
					"reference": "12346578901134W8R1BLBQ0",
					"accountORGNumber": "",
					"customerNumber": "",
					"reportingUnit": "",
					"businessUnit": "311420",
					"postingStatus": "SENT",
					"notifiedTimestamp": 1705408887761,
					"virtualAccount": ""
				}
			],
			"messageInfo": [
				{
					"sender": "343434343",
					"receiver": "ABIN7878780",
					"messageType": "",
					"clearingChannelDomain": "IN_IMPS",
					"clearingChannelId": "",
					"settlementSLA": "",
					"messageId": ""
				}
			],
			"settlementAccount": ""
		},
		"auditInfo": [
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408878779,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "InstructionInitiated",
				"subSignal": "InstructionInitiated"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408878804,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "InstructionQualified",
				"subSignal": "InstructionQualified"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408878805,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "FilterCheckPassed",
				"subSignal": "FilterCheckPassed"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408878840,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "SanctionsScreeningInitiated",
				"subSignal": "AwaitingResponse"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408880841,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "SanctionsScreeningPassed",
				"subSignal": "SanctionsNoHit"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408880973,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "FundsControlInitiated",
				"subSignal": "AwaitingGFCResponse"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408881075,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "FundsControlPass",
				"subSignal": "FundsControlPass"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408881114,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "AccountPostingInitiated",
				"subSignal": "AwaitingAccountingResponse"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408887643,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "AccountPostingPassed",
				"subSignal": "AccountPostingPass"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408887761,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "AccountPostingInitiated",
				"subSignal": "AwaitingAccountingResponse"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408887934,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "Clearing",
				"subSignal": "AwaitingDispatch"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408888832,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "AccountPostingPassed",
				"subSignal": "AccountPostingPass"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408888936,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "AccountPostingPassed",
				"subSignal": "AccountPostingPass"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408889043,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "AccountPostingPassed",
				"subSignal": "AccountPostingPass"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408891620,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "Clearing",
				"subSignal": "AwaitingResponse"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408896076,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "Clearing",
				"subSignal": "Pass"
			},
			{
				"operatorId": "",
				"operatorName": "",
				"timeStamp": 1705408896076,
				"action": "",
				"text": "",
				"activityName": "",
				"activityInformation": "",
				"activityNotes": "",
				"signal": "InstructionCompleted",
				"subSignal": "InstructionCompleted"
			}
		],
		"appliedStandingInstruction": "",
		"crossBorderPayment": "",
		"virtualReference": "",
		"localInstrumentCode": "",
		"sapLegalEntity": "1234",
		"clearingChannelDomain": "IN_IMPS",
		"gpsOpsStatusText": "Completed",
		"clientStatusText": "Completed",
		"pDEIndicator": "",
		"pDMIndicator": "",
		"jPMRole": "DPSP",
		"jPMCustomerName": "JPMC Account A",
		"jPMCustomerAccountNumber": "1000000001",
		"sensitiveClient": "",
		"instructionForCreditorAgent": [],
		"additionalBranches": [
			{
				"branchId": "648",
				"sapLegalEntity": "1234",
				"branchRole": "Clearing Branch"
			},
			{
				"branchId": "648",
				"sapLegalEntity": "1234",
				"branchRole": "Processing Branch"
			}
		],
		"globalAccessClientId": "ABCINDIA",
		"structuredRemittanceInfo": [
			{
				"referredDocInfo": [],
				"creditorReferenceType": "",
				"creditReferenceIssuer": "",
				"additionalRemittanceInformation": [],
				"taxRemittance": {
					"record": []
				},
				"remittanceOutputType": "",
				"garnishmentRemittance": {},
				"remittanceReference": {}
			}
		],
		"relatedRemittanceInfo": [
			{
				"RemittanceLocInfo": {
					"method": "",
					"electronicAddr": "",
					"remittanceLocationPostalAddress": {
						"name": ""
					}
				}
			}
		],
		"paymentRelatedReference": [
			{
				"domain": "CORR_BANK_MESSAGE_ID",
				"value": ""
			},
			{
				"domain": "REMITTANCE_INDICATOR",
				"value": "Y"
			},
			{
				"domain": "REMITTANCE_CAPTURE_ENGINE",
				"value": "343434343"
			},
			{
				"domain": "ROOT_BUSINESS_ENTITY",
				"value": "12345678-2525-4f39-8d63-70d25914ed22"
			}
		],
		"paymentMandateDetails": {
			"mandateIdentification": "",
			"derivedMandateCoreReferenceText": "",
			"sourceType": "",
			"mandateStatus": "",
			"amendmentIndicator": false,
			"preNotificationIdentification": "",
			"mandateReason": "",
			"signature": "",
			"mandateFrequencyPeriod": "",
			"trackingDays": ""
		},
		"settlementCycle": "CHASH01653772432",
		"associatedFileDetails": [],
		"instructionId": "CHASH01653772432",
		"clearingMessageId": "343434343",
		"postingIdentifier": "",
		"UETR": "",
		"Sla": "",
		"paymentSubType": "",
		"headerMessageIdentification": "125006606",
		"payrollIndicator": "N",
		"confidentialInstruction": "",
		"batchDetails": [
			{
				"batchReference": "125006606",
				"batchIdentification": "134YUO89KPSP",
				"batchType": "CLIENT"
			}
		],
		"bulkDetails": [],
		"sourceFlow": "P3-GRAPHITE-NONRTP",
		"originalReceiver": "",
		"executionStartTime": 1705408877945,
		"executionEndTime": 1705429740000,
		"debitBicOrAba": "CHASINBX",
		"instructedAgent": {
			"partyId": [
				{
					"idName": "",
					"idDomain": "FIID",
					"idCategory": "NCLC",
					"AccountType": "",
					"AccountCcy": "",
					"id": "ABIN7878780",
					"schemeName": "IN_IMPS",
					"schemeNameFormat": "",
					"issuer": ""
				}
			],
			"name": "",
			"llName": "",
			"tranLlName": "",
			"placeOfBirth": "",
			"dateOfBirth": "",
			"countryOfResidence": ""
		}
	}
}
""")