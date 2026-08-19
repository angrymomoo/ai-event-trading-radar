# AI Event Trading Radar

AI Event Trading Radar is a personal, non-commercial research prototype for monitoring public information and detecting emerging global events.

The system combines information from multiple public sources, such as news feeds, official announcements, and public social media discussions, and processes them through a centralized event-analysis pipeline.

## Purpose

The project is designed to identify potentially important real-world events, including:

- geopolitical events
- breaking news
- economic developments
- financial market events
- major corporate events
- unusual public discussion activity

The system is intended for research and informational analysis. It does not automatically execute financial trades.

## Data Pipeline

The planned architecture is:

Public data sources  
→ Data collection  
→ Deduplication  
→ Event detection  
→ Relevance scoring  
→ Event classification  
→ Summarization  
→ Structured event output

Reddit will be one of several public information sources used by the system.

## Reddit API Usage

The Reddit integration will use the Reddit Data API in a read-only manner.

The application intends to periodically retrieve recent public posts from a limited number of public subreddits related to:

- world news
- geopolitics
- economics
- investing
- stocks
- market sentiment
- cryptocurrency

Example communities may include:

- r/worldnews
- r/geopolitics
- r/economics
- r/investing
- r/stocks
- r/wallstreetbets
- r/CryptoCurrency

Public Reddit fields may include:

- post title
- post text
- timestamp
- subreddit
- public score
- comment count
- permalink

The application will not:

- submit posts or comments
- vote on Reddit content
- send private messages
- perform moderation actions
- access private Reddit user information

## AI Processing

Public information may be processed by an existing language model for:

- event classification
- relevance analysis
- summarization
- entity extraction

Reddit content will not be used to train or fine-tune an AI or machine-learning model.

## Why an External Backend Is Required

This project runs as an independent backend service outside Reddit.

Reddit is only one of several information sources. The backend needs to combine Reddit data with external news feeds and official public sources in one centralized processing pipeline.

The system also needs to monitor a fixed set of multiple public subreddits from the same backend service rather than operate as an interactive application installed within one Reddit community.

## Privacy and Security

API credentials and other secrets are never stored in this public repository.

Sensitive files, environment variables, runtime databases, logs, and credentials are excluded through `.gitignore`.

The project is intended to comply with Reddit API rate limits, attribution requirements, data deletion requirements, and applicable Reddit developer policies.

## Current Status

Prototype under development.

Reddit Data API integration is pending API access approval.
