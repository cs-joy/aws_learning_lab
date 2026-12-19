docker-compose up -d

until curl -fs http://localhost:4566/_floci/health' do sleep 1; done

# configure credentials
export AWS_ENDPOINT_URL=http://localhost:4566
export AWS_ACCESS_KEY=test
export AWS_SECRET_ACCESS_KEY=test
export AWS_DEFAULT_REGION=us-east-1
