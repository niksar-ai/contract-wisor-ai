import time, datetime
import unittest
from uuid import uuid4, UUID
from langchain_core.documents import Document
from doc2json.service.embeddor import emdeddor
from doc2json.service.extractor import extractor
from doc2json.service.wisor import service_wisor
import logging

logger = logging.getLogger(__name__)
import warnings
from jsonschema import validate, ValidationError

class TestJsonSchema(unittest.TestCase):

    schema = {
        "type": "object",
        "properties": {
            "name": {"type": "string"},
            "age": {"type": "number"},
            "scores": {
                "type": "array",
                "items": {"type": "number"},
            },
            "address": {
                "type": "object",
                "properties": {
                    "street": {"type": "string"},
                    "postcode": {"type": "string"},
                },
                "required": ["street"],
            },
        },
        "required": ["name"],
    }
    schema2 = {
                "$id": "https://example.com/schemas/customer",
                "$schema": "https://json-schema.org/draft/2020-12/schema",

                "type": "object",
                "properties": {
                    "first_name": { "type": "string" },
                    "last_name": { "type": "string" },
                    "shipping_address": { "$ref": "/schemas/address" },
                    "billing_address": { "$ref": "/schemas/address" }
                },
                "required": ["first_name", "last_name", "shipping_address", "billing_address"],

                "$defs": {
                    "address": {
                    "$id": "https://example.com/schemas/address",
                    "$schema": "http://json-schema.org/draft-07/schema#",

                    "type": "object",
                    "properties": {
                        "street_address": { "type": "string" },
                        "city": { "type": "string" },
                        "state": { "$ref": "#/definitions/state" }
                    },
                    "required": ["street_address", "city", "state"],

                    "definitions": {
                        "state": { "enum": ["CA", "NY", "... etc ..."] }
                    }
                    }
                }
            }
    
    # ValidationError: 'street' is a required property
    def test_schema_validate_raises_exception(self):
        
        with self.assertRaises(ValidationError):
            validate(
                instance={
                    "name": "John",
                    "age": 30,
                    "scores": [70, 90],
                    "address": {"postcode": "NY 10005"},
                },
                schema=self.schema,
            )
    
    # No error, the JSON is valid.
    def test_schema_validate(self):
        validate(
            instance={
                "name": "John",
                "age": 30,
                "scores": [70, 90],
                "address": {"street": "Wall Street 1", "postcode": "NY 10005"},
            },
            schema=self.schema,
        )
        
    def test_schema_validate_raises_exception2(self):
        with self.assertRaises(ValidationError):
            validate(
                instance={
                    "street_address": "1600 Pennsylvania Avenue NW",
                    "city": "Washington",
                    "state": "DC"
                },
            schema=self.schema2,
        )
    # No error, the JSON is valid.
    def test_schema_validate2(self):
        validate(
            instance={
                "first_name": "John",
                "last_name": "Doe",
                "scores": [70, 90],
                "shipping_address": {
                    "street_address": "Wall Street 1", 
                    "city": "Newyork", 
                    "state": "NY"
                },
                "billing_address": {
                    "street_address": "Wall Street 2", 
                    "city": "Los Angeles", 
                    "state": "CA"
                },
            },
            schema=self.schema2,
        )



if __name__ == "__main__":
    unittest.main()
