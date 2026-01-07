// k6 load test placeholder
import http from 'k6/http';
import { sleep } from 'k6';

export default function () {
  http.get('http://localhost:8000/');
  sleep(1);
}
