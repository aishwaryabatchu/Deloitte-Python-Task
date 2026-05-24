# import json
# from datetime import datetime


# # ---------------------------
# # FORMAT 1 → UNIFIED FORMAT
# # ---------------------------
# def convertFromFormat1(d):
#     return {
#         "deviceID": d["deviceID"],
#         "deviceType": d["deviceType"],
#         "timestamp": int(d["timestamp"]),
#         "location": d["location"],
#         "operationStatus": d["operationStatus"],
#         "temp": d["temp"]
#     }


# # ---------------------------
# # FORMAT 2 → UNIFIED FORMAT
# # ---------------------------
# def convertFromFormat2(d):
#     # Convert ISO timestamp → epoch milliseconds
#     dt = datetime.fromisoformat(d["timestamp"].replace("Z", "+00:00"))
#     epoch_ms = int(dt.timestamp() * 1000)

#     return {
#         "deviceID": d["device"]["id"],
#         "deviceType": d["device"]["type"],
#         "timestamp": epoch_ms,
#         "location": "/".join([
#             d["country"],
#             d["city"],
#             d["area"],
#             d["factory"],
#             d["section"]
#         ]),
#         "operationStatus": d["data"]["status"],
#         "temp": d["data"]["temperature"]
#     }












# import the necessary modules and libraries
import json, unittest, datetime

# use utf-8 encoding (IMPORTANT FIX)
with open("./data-1.json", "r", encoding="utf-8") as f:
    jsonData1 = json.load(f)

with open("./data-2.json", "r", encoding="utf-8") as f:
    jsonData2 = json.load(f)

with open("./data-result.json", "r", encoding="utf-8") as f:
    jsonExpectedResult = json.load(f)


# ---------------------------
# FORMAT 1 → UNIFIED FORMAT
# ---------------------------
def convertFromFormat1(jsonObject):

    locationParts = jsonObject["location"].split("/")

    result = {
        'deviceID': jsonObject['deviceID'],
        'deviceType': jsonObject['deviceType'],
        'timestamp': jsonObject['timestamp'],
        'location': {
            'country': locationParts[0],
            'city': locationParts[1],
            'area': locationParts[2],
            'factory': locationParts[3],
            'section': locationParts[4]
        },
        'data': {
            'status': jsonObject['operationStatus'],
            'temperature': jsonObject['temp']
        }
    }

    return result


# ---------------------------
# FORMAT 2 → UNIFIED FORMAT
# ---------------------------
def convertFromFormat2(jsonObject):

    data = datetime.datetime.strptime(
        jsonObject['timestamp'],
        '%Y-%m-%dT%H:%M:%S.%fZ'
    )

    timestamp = round((data - datetime.datetime(1970, 1, 1)).total_seconds() * 1000)

    result = {
        'deviceID': jsonObject['device']['id'],
        'deviceType': jsonObject['device']['type'],
        'timestamp': timestamp,
        'location': {
            'country': jsonObject['country'],
            'city': jsonObject['city'],
            'area': jsonObject['area'],
            'factory': jsonObject['factory'],
            'section': jsonObject['section']
        },
        'data': jsonObject['data']
    }

    return result


# ---------------------------
# MAIN ROUTER FUNCTION
# ---------------------------
def main(jsonObject):

    if jsonObject.get('device') is None:
        return convertFromFormat1(jsonObject)
    else:
        return convertFromFormat2(jsonObject)


# ---------------------------
# TEST CASES
# ---------------------------
class TestSolution(unittest.TestCase):

    def test_sanity(self):
        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(result, jsonExpectedResult)

    def test_dataType1(self):
        result = main(jsonData1)
        self.assertEqual(result, jsonExpectedResult)

    def test_dataType2(self):
        result = main(jsonData2)
        self.assertEqual(result, jsonExpectedResult)


if __name__ == '__main__':
    unittest.main()