#! /usr/bin/env python3

import requests

def website_status_checker(url):
		try:
				response = requests.get(url, timeout=10)
				if response.status_code == 200:
						return f"Website '{url}' is UP with Status Code: {response.status_code}"
				else:
						return f"Website '{url}' is DOWN or encountered an issue with Status Code: {response.status_code}"
		except requests.exceptions.RequestException as e:
				return f"Website '{url}' is UNREACHABLE: {e}"

if __name__ == "__main__":
		website_to_check = input("Enter the URL of hte website to check (Ex. https://domain.com): ")
		status_message = website_status_checker(website_to_check)
		print(status_message)