#####
#
# This class is part of the Programming the Internet of Things
# project, and is available via the MIT License, which can be
# found in the LICENSE file at the top level of this repository.
#

import json
import logging

from decimal import Decimal
from json import JSONEncoder

from programmingtheiot.data.ActuatorData import ActuatorData
from programmingtheiot.data.SensorData import SensorData
from programmingtheiot.data.SystemPerformanceData import SystemPerformanceData


class DataUtil:
	"""
	Utility class for converting IoT data objects to and from JSON.
	Handles ActuatorData, SensorData, and SystemPerformanceData.
	"""

	def __init__(self, encodeToUtf8: bool = False):
		self.encodeToUtf8 = encodeToUtf8
		logging.info("Created DataUtil instance.")

	# --------------------------------------------------------------------------
	# Conversion: Object → JSON
	# --------------------------------------------------------------------------

	def actuatorDataToJson(self, data: ActuatorData = None, useDecForFloat: bool = False):
		if not data:
			logging.debug("ActuatorData is null. Returning empty string.")
			return ""
		return self._generateJsonData(obj=data, useDecForFloat=useDecForFloat)

	def sensorDataToJson(self, data: SensorData = None, useDecForFloat: bool = False):
		if not data:
			logging.debug("SensorData is null. Returning empty string.")
			return ""
		return self._generateJsonData(obj=data, useDecForFloat=useDecForFloat)

	def systemPerformanceDataToJson(self, data: SystemPerformanceData = None, useDecForFloat: bool = False):
		if not data:
			logging.debug("SystemPerformanceData is null. Returning empty string.")
			return ""
		return self._generateJsonData(obj=data, useDecForFloat=useDecForFloat)

	# --------------------------------------------------------------------------
	# Conversion: JSON → Object
	# --------------------------------------------------------------------------

	def jsonToActuatorData(self, jsonData: str = None, useDecForFloat: bool = False):
		if not jsonData:
			logging.warning("JSON data is empty or null. Returning None.")
			return None

		jsonStruct = self._formatDataAndLoadDictionary(jsonData, useDecForFloat)
		ad = ActuatorData()
		self._updateIotData(jsonStruct, ad)
		return ad

	def jsonToSensorData(self, jsonData: str = None, useDecForFloat: bool = False):
		if not jsonData:
			logging.warning("JSON data is empty or null. Returning None.")
			return None

		jsonStruct = self._formatDataAndLoadDictionary(jsonData, useDecForFloat)
		sd = SensorData()
		self._updateIotData(jsonStruct, sd)
		return sd

	def jsonToSystemPerformanceData(self, jsonData: str = None, useDecForFloat: bool = False):
		if not jsonData:
			logging.warning("JSON data is empty or null. Returning None.")
			return None

		jsonStruct = self._formatDataAndLoadDictionary(jsonData, useDecForFloat)
		spd = SystemPerformanceData()
		self._updateIotData(jsonStruct, spd)
		return spd

	# --------------------------------------------------------------------------
	# Internal Helper Methods
	# --------------------------------------------------------------------------

	def _formatDataAndLoadDictionary(self, jsonData: str, useDecForFloat: bool = False) -> dict:
		"""
		Cleans JSON data, ensures valid quotes and booleans, and returns a dict.
		"""
		jsonData = jsonData.replace("\'", "\"").replace('False', 'false').replace('True', 'true')

		try:
			if useDecForFloat:
				jsonStruct = json.loads(jsonData, parse_float=Decimal)
			else:
				jsonStruct = json.loads(jsonData)
			return jsonStruct
		except Exception as e:
			logging.error("Error parsing JSON data: %s", e)
			return {}

	def _generateJsonData(self, obj, useDecForFloat: bool = False) -> str:
		"""
		Converts object to JSON using JsonDataEncoder.
		"""
		try:
			if self.encodeToUtf8:
				jsonData = json.dumps(obj, cls=JsonDataEncoder).encode('utf8')
			else:
				jsonData = json.dumps(obj, cls=JsonDataEncoder, indent=4)

			if jsonData:
				jsonData = jsonData.replace("\'", "\"").replace('False', 'false').replace('True', 'true')

			return jsonData
		except Exception as e:
			logging.error("Error generating JSON data: %s", e)
			return ""

	def _updateIotData(self, jsonStruct, obj):
		"""
		Maps a dictionary's values to the attributes of the given object.
		"""
		if not jsonStruct or not obj:
			logging.warning("No data or target object provided for update.")
			return

		varStruct = vars(obj)
		for key in jsonStruct:
			if key in varStruct:
				setattr(obj, key, jsonStruct[key])
			else:
				logging.warning("JSON contains unmapped key: %s", key)


class JsonDataEncoder(JSONEncoder):
	"""
	Simple helper to convert an object's __dict__ to JSON.
	"""

	def default(self, o):
		return o.__dict__
