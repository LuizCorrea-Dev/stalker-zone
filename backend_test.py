#!/usr/bin/env python3
"""
S.T.A.L.K.E.R. DayZ Server API Test Suite
Tests all backend API endpoints for the Chernobyl Survivors server
"""

import requests
import json
import sys
from datetime import datetime
from typing import Dict, Any, List
import os
from pathlib import Path

# Get backend URL from frontend environment
def get_backend_url():
    """Get the backend URL from frontend .env file"""
    frontend_env_path = Path(__file__).parent / "frontend" / ".env"
    
    if not frontend_env_path.exists():
        print("❌ Frontend .env file not found")
        return None
    
    with open(frontend_env_path, 'r') as f:
        for line in f:
            if line.startswith('REACT_APP_BACKEND_URL='):
                url = line.split('=', 1)[1].strip()
                return url
    
    print("❌ REACT_APP_BACKEND_URL not found in frontend .env")
    return None

class STALKERAPITester:
    def __init__(self):
        self.base_url = get_backend_url()
        if not self.base_url:
            print("❌ Could not determine backend URL")
            sys.exit(1)
        
        self.api_url = f"{self.base_url}/api"
        self.session = requests.Session()
        self.test_results = []
        
        print(f"🎯 Testing S.T.A.L.K.E.R. DayZ Server API")
        print(f"🌐 Backend URL: {self.base_url}")
        print(f"🔗 API Base URL: {self.api_url}")
        print("=" * 60)

    def log_test(self, endpoint: str, status: str, message: str, details: Dict = None):
        """Log test result"""
        result = {
            "endpoint": endpoint,
            "status": status,
            "message": message,
            "timestamp": datetime.now().isoformat(),
            "details": details or {}
        }
        self.test_results.append(result)
        
        status_icon = "✅" if status == "PASS" else "❌" if status == "FAIL" else "⚠️"
        print(f"{status_icon} {endpoint}: {message}")
        
        if details and status != "PASS":
            for key, value in details.items():
                print(f"   {key}: {value}")

    def test_endpoint(self, endpoint: str, expected_status: int = 200, 
                     validate_func=None, description: str = ""):
        """Generic endpoint tester"""
        try:
            url = f"{self.api_url}{endpoint}"
            response = self.session.get(url, timeout=10)
            
            # Check status code
            if response.status_code != expected_status:
                self.log_test(
                    endpoint, 
                    "FAIL", 
                    f"Expected status {expected_status}, got {response.status_code}",
                    {"response_text": response.text[:500]}
                )
                return False
            
            # Check if response is JSON
            try:
                data = response.json()
            except json.JSONDecodeError:
                self.log_test(
                    endpoint,
                    "FAIL", 
                    "Response is not valid JSON",
                    {"response_text": response.text[:500]}
                )
                return False
            
            # Check CORS headers
            cors_headers = {
                "access-control-allow-origin": response.headers.get("access-control-allow-origin"),
                "access-control-allow-methods": response.headers.get("access-control-allow-methods"),
                "access-control-allow-headers": response.headers.get("access-control-allow-headers")
            }
            
            # Custom validation
            if validate_func:
                validation_result = validate_func(data, response)
                if not validation_result["valid"]:
                    self.log_test(
                        endpoint,
                        "FAIL",
                        validation_result["message"],
                        validation_result.get("details", {})
                    )
                    return False
            
            self.log_test(
                endpoint,
                "PASS",
                description or "Endpoint working correctly",
                {
                    "response_size": len(response.text),
                    "cors_origin": cors_headers["access-control-allow-origin"],
                    "data_keys": list(data.keys()) if isinstance(data, dict) else f"Array with {len(data)} items"
                }
            )
            return True
            
        except requests.exceptions.RequestException as e:
            self.log_test(
                endpoint,
                "FAIL",
                f"Request failed: {str(e)}",
                {"error_type": type(e).__name__}
            )
            return False
        except Exception as e:
            self.log_test(
                endpoint,
                "FAIL", 
                f"Unexpected error: {str(e)}",
                {"error_type": type(e).__name__}
            )
            return False

    def validate_health_check(self, data: Dict, response) -> Dict:
        """Validate health check response"""
        required_fields = ["status", "message", "timestamp"]
        
        for field in required_fields:
            if field not in data:
                return {
                    "valid": False,
                    "message": f"Missing required field: {field}",
                    "details": {"received_fields": list(data.keys())}
                }
        
        if data["status"] != "healthy":
            return {
                "valid": False,
                "message": f"Expected status 'healthy', got '{data['status']}'",
                "details": {"full_response": data}
            }
        
        # Check for S.T.A.L.K.E.R. themed message
        if "zone" not in data["message"].lower():
            return {
                "valid": False,
                "message": "Health check message should contain S.T.A.L.K.E.R. themed content",
                "details": {"message": data["message"]}
            }
        
        return {"valid": True, "message": "Health check validation passed"}

    def validate_rules(self, data: Dict, response) -> Dict:
        """Validate server rules response"""
        required_fields = ["id", "title", "subtitle", "sections", "created_at", "updated_at"]
        
        for field in required_fields:
            if field not in data:
                return {
                    "valid": False,
                    "message": f"Missing required field: {field}",
                    "details": {"received_fields": list(data.keys())}
                }
        
        # Validate sections structure
        if not isinstance(data["sections"], list) or len(data["sections"]) == 0:
            return {
                "valid": False,
                "message": "Sections should be a non-empty list",
                "details": {"sections_type": type(data["sections"]), "sections_length": len(data.get("sections", []))}
            }
        
        # Check first section structure
        section = data["sections"][0]
        section_fields = ["id", "title", "description", "rules"]
        for field in section_fields:
            if field not in section:
                return {
                    "valid": False,
                    "message": f"Section missing required field: {field}",
                    "details": {"section_fields": list(section.keys())}
                }
        
        return {"valid": True, "message": "Rules validation passed"}

    def validate_lore_chapters(self, data: List, response) -> Dict:
        """Validate lore chapters response"""
        if not isinstance(data, list):
            return {
                "valid": False,
                "message": "Lore response should be a list",
                "details": {"response_type": type(data)}
            }
        
        if len(data) == 0:
            return {
                "valid": False,
                "message": "No lore chapters found",
                "details": {"chapters_count": 0}
            }
        
        # Check first chapter structure
        chapter = data[0]
        required_fields = ["id", "chapter_id", "title", "text", "image_description", "order"]
        
        for field in required_fields:
            if field not in chapter:
                return {
                    "valid": False,
                    "message": f"Chapter missing required field: {field}",
                    "details": {"chapter_fields": list(chapter.keys())}
                }
        
        # Check if chapters are ordered
        orders = [ch.get("order", 0) for ch in data]
        if orders != sorted(orders):
            return {
                "valid": False,
                "message": "Chapters are not properly ordered by sequence",
                "details": {"orders": orders}
            }
        
        return {"valid": True, "message": f"Lore chapters validation passed ({len(data)} chapters)"}

    def validate_lore_chapter(self, data: Dict, response) -> Dict:
        """Validate single lore chapter response"""
        required_fields = ["id", "chapter_id", "title", "text", "image_description", "order"]
        
        for field in required_fields:
            if field not in data:
                return {
                    "valid": False,
                    "message": f"Missing required field: {field}",
                    "details": {"received_fields": list(data.keys())}
                }
        
        return {"valid": True, "message": "Single lore chapter validation passed"}

    def validate_tips(self, data: List, response) -> Dict:
        """Validate survival tips response"""
        if not isinstance(data, list):
            return {
                "valid": False,
                "message": "Tips response should be a list",
                "details": {"response_type": type(data)}
            }
        
        if len(data) == 0:
            return {
                "valid": False,
                "message": "No survival tips found",
                "details": {"tips_count": 0}
            }
        
        # Check first tip structure
        tip = data[0]
        required_fields = ["id", "title", "excerpt", "content", "author", "date", "category"]
        
        for field in required_fields:
            if field not in tip:
                return {
                    "valid": False,
                    "message": f"Tip missing required field: {field}",
                    "details": {"tip_fields": list(tip.keys())}
                }
        
        return {"valid": True, "message": f"Survival tips validation passed ({len(data)} tips)"}

    def validate_tip_categories(self, data: List, response) -> Dict:
        """Validate tip categories response"""
        if not isinstance(data, list):
            return {
                "valid": False,
                "message": "Categories response should be a list",
                "details": {"response_type": type(data)}
            }
        
        if len(data) == 0:
            return {
                "valid": False,
                "message": "No tip categories found",
                "details": {"categories_count": 0}
            }
        
        # Check if categories are strings
        for category in data:
            if not isinstance(category, str):
                return {
                    "valid": False,
                    "message": "All categories should be strings",
                    "details": {"invalid_category": category, "type": type(category)}
                }
        
        return {"valid": True, "message": f"Tip categories validation passed ({len(data)} categories)"}

    def validate_community_stats(self, data: Dict, response) -> Dict:
        """Validate community stats response"""
        required_fields = ["id", "member_count", "online_count", "discord_link"]
        
        for field in required_fields:
            if field not in data:
                return {
                    "valid": False,
                    "message": f"Missing required field: {field}",
                    "details": {"received_fields": list(data.keys())}
                }
        
        # Validate Discord link format
        if not data["discord_link"].startswith("https://discord.gg/"):
            return {
                "valid": False,
                "message": "Discord link should start with 'https://discord.gg/'",
                "details": {"discord_link": data["discord_link"]}
            }
        
        return {"valid": True, "message": "Community stats validation passed"}

    def validate_forum_posts(self, data: List, response) -> Dict:
        """Validate forum posts response"""
        if not isinstance(data, list):
            return {
                "valid": False,
                "message": "Forum posts response should be a list",
                "details": {"response_type": type(data)}
            }
        
        if len(data) == 0:
            return {
                "valid": False,
                "message": "No forum posts found",
                "details": {"posts_count": 0}
            }
        
        # Check first post structure
        post = data[0]
        required_fields = ["id", "title", "author", "replies", "last_activity"]
        
        for field in required_fields:
            if field not in post:
                return {
                    "valid": False,
                    "message": f"Post missing required field: {field}",
                    "details": {"post_fields": list(post.keys())}
                }
        
        return {"valid": True, "message": f"Forum posts validation passed ({len(data)} posts)"}

    def run_all_tests(self):
        """Run all API endpoint tests"""
        print("🚀 Starting S.T.A.L.K.E.R. DayZ Server API Tests\n")
        
        # Test 1: Health Check
        print("1️⃣ Testing Health Check Endpoint")
        self.test_endpoint(
            "/health",
            validate_func=self.validate_health_check,
            description="Health check endpoint working with S.T.A.L.K.E.R. themed response"
        )
        
        # Test 2: Rules API
        print("\n2️⃣ Testing Rules API")
        self.test_endpoint(
            "/rules",
            validate_func=self.validate_rules,
            description="Server rules endpoint returning structured rule sections"
        )
        
        # Test 3: Lore API
        print("\n3️⃣ Testing Lore API")
        self.test_endpoint(
            "/lore",
            validate_func=self.validate_lore_chapters,
            description="Lore chapters endpoint returning ordered chapters"
        )
        
        # Get first chapter ID for specific chapter test
        try:
            response = self.session.get(f"{self.api_url}/lore", timeout=10)
            if response.status_code == 200:
                chapters = response.json()
                if chapters and len(chapters) > 0:
                    chapter_id = chapters[0]["id"]
                    self.test_endpoint(
                        f"/lore/{chapter_id}",
                        validate_func=self.validate_lore_chapter,
                        description="Specific lore chapter endpoint working"
                    )
                else:
                    self.log_test("/lore/{chapter_id}", "SKIP", "No chapters available to test specific chapter endpoint")
            else:
                self.log_test("/lore/{chapter_id}", "SKIP", "Could not get chapters list for specific chapter test")
        except Exception as e:
            self.log_test("/lore/{chapter_id}", "SKIP", f"Could not test specific chapter: {str(e)}")
        
        # Test 4: Tips API
        print("\n4️⃣ Testing Tips API")
        self.test_endpoint(
            "/tips",
            validate_func=self.validate_tips,
            description="Survival tips endpoint returning tip list"
        )
        
        self.test_endpoint(
            "/tips/categories",
            validate_func=self.validate_tip_categories,
            description="Tip categories endpoint returning category list"
        )
        
        self.test_endpoint(
            "/tips?category=Survival",
            validate_func=self.validate_tips,
            description="Filtered tips by Survival category"
        )
        
        # Test 5: Community API
        print("\n5️⃣ Testing Community API")
        self.test_endpoint(
            "/community/stats",
            validate_func=self.validate_community_stats,
            description="Community stats endpoint returning member counts and Discord link"
        )
        
        self.test_endpoint(
            "/community/posts",
            validate_func=self.validate_forum_posts,
            description="Forum posts endpoint returning recent posts"
        )
        
        # Print summary
        self.print_summary()

    def print_summary(self):
        """Print test summary"""
        print("\n" + "=" * 60)
        print("📊 TEST SUMMARY")
        print("=" * 60)
        
        passed = len([r for r in self.test_results if r["status"] == "PASS"])
        failed = len([r for r in self.test_results if r["status"] == "FAIL"])
        skipped = len([r for r in self.test_results if r["status"] == "SKIP"])
        total = len(self.test_results)
        
        print(f"✅ Passed: {passed}")
        print(f"❌ Failed: {failed}")
        print(f"⚠️ Skipped: {skipped}")
        print(f"📈 Total: {total}")
        
        if failed > 0:
            print(f"\n❌ FAILED TESTS:")
            for result in self.test_results:
                if result["status"] == "FAIL":
                    print(f"   • {result['endpoint']}: {result['message']}")
        
        success_rate = (passed / (total - skipped)) * 100 if (total - skipped) > 0 else 0
        print(f"\n🎯 Success Rate: {success_rate:.1f}%")
        
        if success_rate >= 90:
            print("🎉 Excellent! S.T.A.L.K.E.R. DayZ Server API is working great!")
        elif success_rate >= 70:
            print("👍 Good! Most endpoints are working, minor issues to address.")
        else:
            print("⚠️ Issues detected! Several endpoints need attention.")

if __name__ == "__main__":
    tester = STALKERAPITester()
    tester.run_all_tests()