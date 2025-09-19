#!/usr/bin/env python3
"""
Backend API Testing for Telegram Bot Admin Dashboard
Tests all API endpoints with comprehensive scenarios
"""

import requests
import json
import time
from datetime import datetime
import sys

# Base URL from environment
BASE_URL = "https://indonesian-chat-3.preview.emergentagent.com/api"

class TelegramBotAPITester:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.test_results = []
        self.mock_chat_id = 123456789  # Mock chat ID for testing
        
    def log_test(self, test_name, status, message, response_data=None):
        """Log test results"""
        result = {
            "test": test_name,
            "status": status,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "response_data": response_data
        }
        self.test_results.append(result)
        
        status_icon = "✅" if status == "PASS" else "❌" if status == "FAIL" else "⚠️"
        print(f"{status_icon} {test_name}: {message}")
        
        if response_data and status == "FAIL":
            print(f"   Response: {response_data}")
    
    def test_root_endpoint(self):
        """Test GET /api/ - Basic info and bot status"""
        try:
            response = self.session.get(f"{self.base_url}/")
            
            if response.status_code == 200:
                data = response.json()
                if "message" in data and "bot_status" in data:
                    self.log_test(
                        "GET /api/ - Root endpoint", 
                        "PASS", 
                        f"Bot status: {data['bot_status']}, Message: {data['message']}", 
                        data
                    )
                    return True
                else:
                    self.log_test(
                        "GET /api/ - Root endpoint", 
                        "FAIL", 
                        "Missing required fields in response", 
                        data
                    )
            else:
                self.log_test(
                    "GET /api/ - Root endpoint", 
                    "FAIL", 
                    f"HTTP {response.status_code}: {response.text}", 
                    response.text
                )
        except Exception as e:
            self.log_test("GET /api/ - Root endpoint", "FAIL", f"Exception: {str(e)}")
        return False
    
    def test_bot_stats(self):
        """Test GET /api/bot/stats - User statistics"""
        try:
            response = self.session.get(f"{self.base_url}/bot/stats")
            
            if response.status_code == 200:
                data = response.json()
                required_fields = ["total_users", "pending_users", "approved_users", "rejected_users", "blocked_users"]
                
                if all(field in data for field in required_fields):
                    stats_summary = f"Total: {data['total_users']}, Pending: {data['pending_users']}, Approved: {data['approved_users']}, Rejected: {data['rejected_users']}, Blocked: {data['blocked_users']}"
                    self.log_test(
                        "GET /api/bot/stats - User statistics", 
                        "PASS", 
                        f"Stats retrieved successfully - {stats_summary}", 
                        data
                    )
                    return True
                else:
                    missing_fields = [field for field in required_fields if field not in data]
                    self.log_test(
                        "GET /api/bot/stats - User statistics", 
                        "FAIL", 
                        f"Missing fields: {missing_fields}", 
                        data
                    )
            else:
                self.log_test(
                    "GET /api/bot/stats - User statistics", 
                    "FAIL", 
                    f"HTTP {response.status_code}: {response.text}", 
                    response.text
                )
        except Exception as e:
            self.log_test("GET /api/bot/stats - User statistics", "FAIL", f"Exception: {str(e)}")
        return False
    
    def test_get_all_users(self):
        """Test GET /api/users - All registered users"""
        try:
            response = self.session.get(f"{self.base_url}/users")
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    self.log_test(
                        "GET /api/users - All users", 
                        "PASS", 
                        f"Retrieved {len(data)} users successfully", 
                        {"user_count": len(data), "sample": data[:2] if data else []}
                    )
                    return True
                else:
                    self.log_test(
                        "GET /api/users - All users", 
                        "FAIL", 
                        "Response is not a list", 
                        data
                    )
            else:
                self.log_test(
                    "GET /api/users - All users", 
                    "FAIL", 
                    f"HTTP {response.status_code}: {response.text}", 
                    response.text
                )
        except Exception as e:
            self.log_test("GET /api/users - All users", "FAIL", f"Exception: {str(e)}")
        return False
    
    def test_get_pending_users(self):
        """Test GET /api/users/pending - Pending approval users"""
        try:
            response = self.session.get(f"{self.base_url}/users/pending")
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    self.log_test(
                        "GET /api/users/pending - Pending users", 
                        "PASS", 
                        f"Retrieved {len(data)} pending users successfully", 
                        {"pending_count": len(data), "sample": data[:2] if data else []}
                    )
                    return True
                else:
                    self.log_test(
                        "GET /api/users/pending - Pending users", 
                        "FAIL", 
                        "Response is not a list", 
                        data
                    )
            else:
                self.log_test(
                    "GET /api/users/pending - Pending users", 
                    "FAIL", 
                    f"HTTP {response.status_code}: {response.text}", 
                    response.text
                )
        except Exception as e:
            self.log_test("GET /api/users/pending - Pending users", "FAIL", f"Exception: {str(e)}")
        return False
    
    def test_user_actions(self):
        """Test POST /api/users/{chat_id}/action - User management actions"""
        actions = ["approve", "reject", "block"]
        
        for action in actions:
            try:
                payload = {
                    "action": action,
                    "admin_username": "syahar"
                }
                
                response = self.session.post(
                    f"{self.base_url}/users/{self.mock_chat_id}/action",
                    json=payload
                )
                
                if response.status_code == 404:
                    # Expected for mock chat_id that doesn't exist
                    self.log_test(
                        f"POST /api/users/{{chat_id}}/action - {action}", 
                        "PASS", 
                        f"Correctly returned 404 for non-existent user (mock chat_id: {self.mock_chat_id})", 
                        {"status_code": 404, "action": action}
                    )
                elif response.status_code == 200:
                    data = response.json()
                    if "status" in data and data["status"] == "success":
                        self.log_test(
                            f"POST /api/users/{{chat_id}}/action - {action}", 
                            "PASS", 
                            f"Action {action} executed successfully", 
                            data
                        )
                    else:
                        self.log_test(
                            f"POST /api/users/{{chat_id}}/action - {action}", 
                            "FAIL", 
                            "Unexpected response format", 
                            data
                        )
                else:
                    self.log_test(
                        f"POST /api/users/{{chat_id}}/action - {action}", 
                        "FAIL", 
                        f"HTTP {response.status_code}: {response.text}", 
                        response.text
                    )
            except Exception as e:
                self.log_test(f"POST /api/users/{{chat_id}}/action - {action}", "FAIL", f"Exception: {str(e)}")
        
        # Test invalid action
        try:
            payload = {
                "action": "invalid_action",
                "admin_username": "syahar"
            }
            
            response = self.session.post(
                f"{self.base_url}/users/{self.mock_chat_id}/action",
                json=payload
            )
            
            if response.status_code == 400:
                self.log_test(
                    "POST /api/users/{chat_id}/action - Invalid action", 
                    "PASS", 
                    "Correctly rejected invalid action with 400 error", 
                    {"status_code": 400}
                )
            elif response.status_code == 404:
                self.log_test(
                    "POST /api/users/{chat_id}/action - Invalid action", 
                    "PASS", 
                    "User not found (404) - expected for mock data", 
                    {"status_code": 404}
                )
            else:
                self.log_test(
                    "POST /api/users/{chat_id}/action - Invalid action", 
                    "FAIL", 
                    f"Expected 400 or 404, got {response.status_code}: {response.text}", 
                    response.text
                )
        except Exception as e:
            self.log_test("POST /api/users/{chat_id}/action - Invalid action", "FAIL", f"Exception: {str(e)}")
    
    def test_bot_control(self):
        """Test POST /api/bot/start and POST /api/bot/stop - Bot control"""
        # Test bot start
        try:
            response = self.session.post(f"{self.base_url}/bot/start")
            
            if response.status_code == 200:
                data = response.json()
                if "status" in data:
                    self.log_test(
                        "POST /api/bot/start - Start bot", 
                        "PASS", 
                        f"Bot start response: {data['status']} - {data.get('message', '')}", 
                        data
                    )
                else:
                    self.log_test(
                        "POST /api/bot/start - Start bot", 
                        "FAIL", 
                        "Missing status in response", 
                        data
                    )
            else:
                self.log_test(
                    "POST /api/bot/start - Start bot", 
                    "FAIL", 
                    f"HTTP {response.status_code}: {response.text}", 
                    response.text
                )
        except Exception as e:
            self.log_test("POST /api/bot/start - Start bot", "FAIL", f"Exception: {str(e)}")
        
        # Wait a moment before testing stop
        time.sleep(1)
        
        # Test bot stop
        try:
            response = self.session.post(f"{self.base_url}/bot/stop")
            
            if response.status_code == 200:
                data = response.json()
                if "status" in data:
                    self.log_test(
                        "POST /api/bot/stop - Stop bot", 
                        "PASS", 
                        f"Bot stop response: {data['status']} - {data.get('message', '')}", 
                        data
                    )
                else:
                    self.log_test(
                        "POST /api/bot/stop - Stop bot", 
                        "FAIL", 
                        "Missing status in response", 
                        data
                    )
            else:
                self.log_test(
                    "POST /api/bot/stop - Stop bot", 
                    "FAIL", 
                    f"HTTP {response.status_code}: {response.text}", 
                    response.text
                )
        except Exception as e:
            self.log_test("POST /api/bot/stop - Stop bot", "FAIL", f"Exception: {str(e)}")
    
    def test_bot_logs(self):
        """Test GET /api/bot/logs - Bot activity logs"""
        try:
            response = self.session.get(f"{self.base_url}/bot/logs")
            
            if response.status_code == 200:
                data = response.json()
                if isinstance(data, list):
                    self.log_test(
                        "GET /api/bot/logs - Bot logs", 
                        "PASS", 
                        f"Retrieved {len(data)} log entries successfully", 
                        {"log_count": len(data), "sample": data[:2] if data else []}
                    )
                    return True
                else:
                    self.log_test(
                        "GET /api/bot/logs - Bot logs", 
                        "FAIL", 
                        "Response is not a list", 
                        data
                    )
            else:
                self.log_test(
                    "GET /api/bot/logs - Bot logs", 
                    "FAIL", 
                    f"HTTP {response.status_code}: {response.text}", 
                    response.text
                )
        except Exception as e:
            self.log_test("GET /api/bot/logs - Bot logs", "FAIL", f"Exception: {str(e)}")
        return False
    
    def run_all_tests(self):
        """Run all API tests"""
        print(f"🚀 Starting Telegram Bot API Tests")
        print(f"📍 Base URL: {self.base_url}")
        print(f"⏰ Test started at: {datetime.now().isoformat()}")
        print("=" * 60)
        
        # Run all tests
        self.test_root_endpoint()
        self.test_bot_stats()
        self.test_get_all_users()
        self.test_get_pending_users()
        self.test_user_actions()
        self.test_bot_control()
        self.test_bot_logs()
        
        print("=" * 60)
        
        # Summary
        total_tests = len(self.test_results)
        passed_tests = len([r for r in self.test_results if r["status"] == "PASS"])
        failed_tests = len([r for r in self.test_results if r["status"] == "FAIL"])
        
        print(f"📊 TEST SUMMARY:")
        print(f"   Total Tests: {total_tests}")
        print(f"   ✅ Passed: {passed_tests}")
        print(f"   ❌ Failed: {failed_tests}")
        print(f"   📈 Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        
        if failed_tests > 0:
            print(f"\n❌ FAILED TESTS:")
            for result in self.test_results:
                if result["status"] == "FAIL":
                    print(f"   - {result['test']}: {result['message']}")
        
        print(f"\n⏰ Test completed at: {datetime.now().isoformat()}")
        
        return passed_tests, failed_tests, total_tests

def main():
    """Main test execution"""
    tester = TelegramBotAPITester()
    passed, failed, total = tester.run_all_tests()
    
    # Exit with appropriate code
    sys.exit(0 if failed == 0 else 1)

if __name__ == "__main__":
    main()