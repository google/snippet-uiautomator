# Copyright 2026 Google Inc. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Tests for snippet_uiautomator.uiobject2."""

from unittest import mock

from snippet_uiautomator import byselector
from snippet_uiautomator import uiobject2


def test_range_info_returns_rpc_result():
  range_info = {
      'type': 1,
      'min': 0.0,
      'max': 1.0,
      'current': 0.5,
  }
  mock_ui = mock.Mock()
  mock_ui.getRangeInfo.return_value = range_info
  selector = byselector.BySelector(desc='Slider')
  obj = uiobject2.UiObject2(mock_ui, selector)

  assert obj.range_info == range_info
  mock_ui.getRangeInfo.assert_called_once_with(selector.to_dict())


def test_range_info_with_non_finite_bounds_returns_none_fields():
  range_info = {
      'type': 1,
      'min': None,
      'max': 1.0,
      'current': 0.5,
  }
  mock_ui = mock.Mock()
  mock_ui.getRangeInfo.return_value = range_info
  selector = byselector.BySelector(desc='Slider')
  obj = uiobject2.UiObject2(mock_ui, selector)

  assert obj.range_info == range_info
  mock_ui.getRangeInfo.assert_called_once_with(selector.to_dict())


def test_range_info_returns_none_when_unset():
  mock_ui = mock.Mock()
  mock_ui.getRangeInfo.return_value = None
  selector = byselector.BySelector(text='Button')
  obj = uiobject2.UiObject2(mock_ui, selector)

  assert obj.range_info is None
  mock_ui.getRangeInfo.assert_called_once_with(selector.to_dict())


def test_state_description_returns_rpc_result():
  mock_ui = mock.Mock()
  mock_ui.getStateDescription.return_value = '50 percent'
  selector = byselector.BySelector(desc='Slider')
  obj = uiobject2.UiObject2(mock_ui, selector)

  assert obj.state_description == '50 percent'
  mock_ui.getStateDescription.assert_called_once_with(selector.to_dict())


def test_state_description_returns_empty_when_unset():
  mock_ui = mock.Mock()
  mock_ui.getStateDescription.return_value = ''
  selector = byselector.BySelector(text='Button')
  obj = uiobject2.UiObject2(mock_ui, selector)

  assert obj.state_description == ''
  mock_ui.getStateDescription.assert_called_once_with(selector.to_dict())
