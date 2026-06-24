import re
import json
from pydantic import BaseModel, ValidationError
from typing import get_type_hints

def model_to_json(model_instance):
  """
  converts a pydantic model instance to a JSON string
  
  Args:
      model_instance (BaseModel): An instance of a Pydantic model.
      
  Returns:
      str: A JSON string representation of the model instance.
  """
  return model_instance.json()

def extract_json_new(text_response):
  """Extract the first valid JSON object or array from a string."""
  cleaned_text = _strip_markdown_code_blocks(text_response)

  for opener in ("{", "["):
    for match in re.finditer(re.escape(opener), cleaned_text):
      json_str = _extract_json_from(cleaned_text, match.start())
      if not json_str:
        continue
      try:
        return json.loads(json_str)
      except json.JSONDecodeError:
        continue
  return None


def _strip_markdown_code_blocks(text):
  text = re.sub(r"```(?:json\n)?([\s\S]*?)```", r"\1", text)
  text = re.sub(r"`([^`]*?)`", r"\1", text)
  return text


def _extract_json_from(text, start_index):
  opener = text[start_index]
  closer = "}" if opener == "{" else "]"
  balance = 0
  in_string = False
  escape = False

  for index in range(start_index, len(text)):
    char = text[index]
    if char == '"' and not escape:
      in_string = not in_string
    if char == '\\' and in_string:
      escape = not escape
      continue
    escape = False

    if not in_string:
      if char == opener:
        balance += 1
      elif char == closer:
        balance -= 1
        if balance == 0:
          return text[start_index:index + 1]
  return None


def validate_json_with_model(json_obj, json_data):
  """
  Validates a JSON object against a Pydantic model.
  
  Args:
      json_obj (dict or list): The JSON object to validate.
      json_data (BaseModel): The Pydantic model class to validate against.

  Returns:
      tuple: A tuple containing the validated data and a list of validation errors (if any).
  """
  if isinstance(json_obj, dict):
    try:
      validated_data = json_data(**json_obj)
      return validated_data, []
    except ValidationError as e:
      return None, list(e.errors())
  elif isinstance(json_obj, list):
    validated_data = []
    validation_errors = []
    for item in json_obj:
      data, errors = validate_json_with_model(item, json_data)
      validated_data.append(data)
      validation_errors.extend(errors)
    return validated_data, validation_errors
  else:
    raise ValueError("Invalid json data type.expected dict or list")
  return validated_data,validation_errors


