import base64
import os
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
import pickle

class SaveData:
	def __init__(self, filename, password=""):
		self.__filename=filename
		self.__password=password
		if self.__password:
			self.__password=self.__password.encode()
			#A default salt. You can obtain one using os.urandom(16)
			salt=b"\x91-M\xb2\xa9\xa4|\xfbW\x1e\xc5\xd8\x05\xef\x16\xec"
			kdf=PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=100000, backend=default_backend())
			self.__password=base64.urlsafe_b64encode(kdf.derive(self.__password))
			self.__decrypter=Fernet(self.__password)
		self.__dict={}

	def load(self):
		if not self.__password:
			with open(self.__filename, "rb") as file:
				self.__dict=pickle.load(file)
		else:
			with open(self.__filename, "rb") as file:
				data=file.read()
				data=pickle.loads(data)
				data=self.__decrypter.decrypt(data)
				self.__dict=pickle.loads(data)

	def save(self):
		if not self.__password:
			with open(self.__filename, "wb") as file:
				pickle.dump(self.__dict, file)
		else:
			with open(self.__filename, "wb") as file:
				data=self.__decrypter.encrypt(pickle.dumps(self.__dict))
				pickle.dump(data, file)

	def add(self, name, value):
		self.__dict[name]=value

	def read(self, name):
		return self.__dict.get(name, None)
