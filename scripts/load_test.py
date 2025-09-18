#!/usr/bin/env python
"""
Simple load testing script for YouTube Clone API.
"""
import requests
import time
import threading
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed

# Configuration
BASE_URL = 'http://localhost:5000'
API_BASE = f"{BASE_URL}/api"
MAX_WORKERS = 10

def test_endpoint(url, method='GET', data=None):
    """Test a single endpoint."""
    try:
        start_time = time.time()
        if method == 'GET':
            response = requests.get(url)
        elif method == 'POST':
            response = requests.post(url, json=data)
        end_time = time.time()
        
        return {
            'url': url,
            'status_code': response.status_code,
            'response_time': end_time - start_time,
            'success': response.status_code < 400
        }
    except Exception as e:
        return {
            'url': url,
            'status_code': 0,
            'response_time': time.time() - start_time,
            'success': False,
            'error': str(e)
        }

def load_test(endpoints, num_requests=100, concurrency=5):
    """Run load test on endpoints."""
    print(f"Starting load test with {num_requests} requests and concurrency {concurrency}")
    
    results = []
    start_time = time.time()
    
    with ThreadPoolExecutor(max_workers=concurrency) as executor:
        # Create futures
        futures = []
        for i in range(num_requests):
            endpoint = endpoints[i % len(endpoints)]
            future = executor.submit(
                test_endpoint, 
                endpoint['url'], 
                endpoint.get('method', 'GET'),
                endpoint.get('data')
            )
            futures.append(future)
        
        # Collect results
        for future in as_completed(futures):
            result = future.result()
            results.append(result)
            if len(results) % 10 == 0:
                print(f"Completed {len(results)}/{num_requests} requests")
    
    end_time = time.time()
    total_time = end_time - start_time
    
    # Analyze results
    successful_requests = sum(1 for r in results if r['success'])
    failed_requests = len(results) - successful_requests
    total_responses = len(results)
    
    response_times = [r['response_time'] for r in results if r['success']]
    avg_response_time = sum(response_times) / len(response_times) if response_times else 0
    min_response_time = min(response_times) if response_times else 0
    max_response_time = max(response_times) if response_times else 0
    
    requests_per_second = total_responses / total_time if total_time > 0 else 0
    
    print("\n" + "="*50)
    print("LOAD TEST RESULTS")
    print("="*50)
    print(f"Total requests: {total_responses}")
    print(f"Successful requests: {successful_requests}")
    print(f"Failed requests: {failed_requests}")
    print(f"Success rate: {successful_requests/total_responses*100:.2f}%")
    print(f"Total time: {total_time:.2f} seconds")
    print(f"Requests per second: {requests_per_second:.2f}")
    print(f"Average response time: {avg_response_time:.4f} seconds")
    print(f"Min response time: {min_response_time:.4f} seconds")
    print(f"Max response time: {max_response_time:.4f} seconds")
    
    # Show failed requests
    if failed_requests > 0:
        print("\nFailed requests:")
        for result in results:
            if not result['success']:
                print(f"  {result['url']} - {result.get('error', 'Status ' + str(result['status_code']))}")
    
    return results

def main():
    """Main function."""
    parser = argparse.ArgumentParser(description='Load test YouTube Clone API')
    parser.add_argument('-n', '--requests', type=int, default=100, help='Number of requests')
    parser.add_argument('-c', '--concurrency', type=int, default=5, help='Concurrency level')
    args = parser.parse_args()
    
    # Define endpoints to test
    endpoints = [
        {'url': f'{API_BASE}/videos', 'method': 'GET'},
        {'url': f'{BASE_URL}/health', 'method': 'GET'},
        # Add more endpoints as needed
    ]
    
    load_test(endpoints, args.requests, args.concurrency)

if __name__ == '__main__':
    main()