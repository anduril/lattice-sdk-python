# This file was auto-generated from our API Definition.

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.pagination import AsyncPager, SyncPager
from ..core.request_options import RequestOptions
from ..types.list_response import ListResponse
from ..types.path_metadata import PathMetadata
from .raw_client import AsyncRawObjectsClient, RawObjectsClient
from .types.get_object_request_accept_encoding import GetObjectRequestAcceptEncoding

# this is used as the default value for optional parameters
OMIT = typing.cast(typing.Any, ...)


class ObjectsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawObjectsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawObjectsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawObjectsClient
        """
        return self._raw_client

    def list_objects(
        self,
        *,
        prefix: typing.Optional[str] = None,
        since_timestamp: typing.Optional[dt.datetime] = None,
        page_token: typing.Optional[str] = None,
        all_objects_in_mesh: typing.Optional[bool] = None,
        max_page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SyncPager[PathMetadata, ListResponse]:
        """
        Lists objects in your environment. You can define a prefix to list a subset of your objects. If you do not set a prefix, Lattice returns all available objects. By default this endpoint will list local objects only.

        Parameters
        ----------
        prefix : typing.Optional[str]
            Filters the objects based on the specified prefix path. If no path is specified, all objects are returned.

        since_timestamp : typing.Optional[dt.datetime]
            Filters out objects whose `last_updated_at` is earlier than this timestamp.

            `last_updated_at` records when an object arrived on the node that holds it, so this filter selects objects that arrived since the given time. It is not the time the object was authored: a copy that reaches a node later carries the later arrival time.

        page_token : typing.Optional[str]
            Opaque cursor for continuing the same list request. Start a new listing without the previous cursor if any query parameter or listing scope changes.

        all_objects_in_mesh : typing.Optional[bool]
            Lists objects across all environment nodes in a Lattice Mesh. When false or unset, only objects held by the local node are returned.

        max_page_size : typing.Optional[int]
            Sets the maximum number of items that should be returned on a single page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncPager[PathMetadata, ListResponse]
            Successful operation

        Examples
        --------
        from anduril import Lattice

        client = Lattice(
            client_id="YOUR_CLIENT_ID",
            client_secret="YOUR_CLIENT_SECRET",
        )
        response = client.objects.list_objects()
        for item in response:
            print(item)
        # alternatively, you can paginate page-by-page
        for page in response.iter_pages():
            print(page)
        """
        return self._raw_client.list_objects(
            prefix=prefix,
            since_timestamp=since_timestamp,
            page_token=page_token,
            all_objects_in_mesh=all_objects_in_mesh,
            max_page_size=max_page_size,
            request_options=request_options,
        )

    def get_object(
        self,
        object_path: str,
        *,
        accept_encoding: typing.Optional[GetObjectRequestAcceptEncoding] = None,
        priority: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Fetches an object from your environment using the objectPath path parameter.

        The node serves objects it already stores regardless of their size. Otherwise, it pulls a full copy from another node and stores it locally before sending any object data.

        Before pulling, the node checks the object size for that path, which it also reports in the `Content-Length` header of a `HEAD` response. If that size exceeds the node's object size limit (the same limit as for uploads), the node returns HTTP 507 (`INSUFFICIENT_STORAGE`) without pulling the object. If the node doesn't know the size for that path (for example, after a recent upload to another node), it tries to pull the object without checking its size.

        Parameters
        ----------
        object_path : str
            The path of the object to fetch.

        accept_encoding : typing.Optional[GetObjectRequestAcceptEncoding]
            If set, Lattice will compress the response using the specified compression method. If the header is not defined, or the compression method is set to `identity`, no compression will be applied to the response.

        priority : typing.Optional[str]
            Indicates a client's preference for the priority of the response. The value is a structured header as defined in RFC 9218. If you do not set the header, Lattice uses the default priority set for the environment. Incremental delivery directives are not supported and will be ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]
            Successful operation

        Examples
        --------
        from anduril import Lattice

        client = Lattice(
            client_id="YOUR_CLIENT_ID",
            client_secret="YOUR_CLIENT_SECRET",
        )
        client.objects.get_object(
            object_path="objectPath",
        )
        """
        with self._raw_client.get_object(
            object_path, accept_encoding=accept_encoding, priority=priority, request_options=request_options
        ) as r:
            yield from r.data

    def upload_object(
        self,
        object_path: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PathMetadata:
        """
        Uploads an object. A node's default object size limit is 1 GiB (1,073,741,824 bytes). A node can have a higher configured limit, up to 100 GiB (107,374,182,400 bytes). The limit can't be set below 1 GiB.

        If the value of the required `Content-Length` header exceeds the node's limit, the node returns HTTP 413 (`CONTENT_TOO_LARGE`). The error message gives the limit in bytes.

        Parameters
        ----------
        object_path : str
            Path of the Object that is to be uploaded.

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PathMetadata
            Successful upload

        Examples
        --------
        from anduril import Lattice

        client = Lattice(
            client_id="YOUR_CLIENT_ID",
            client_secret="YOUR_CLIENT_SECRET",
        )
        client.objects.upload_object(
            object_path="objectPath",
        )
        """
        _response = self._raw_client.upload_object(object_path, request=request, request_options=request_options)
        return _response.data

    def delete_object(self, object_path: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes an object from your environment given the objectPath path parameter.

        Parameters
        ----------
        object_path : str
            The path of the object to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from anduril import Lattice

        client = Lattice(
            client_id="YOUR_CLIENT_ID",
            client_secret="YOUR_CLIENT_SECRET",
        )
        client.objects.delete_object(
            object_path="objectPath",
        )
        """
        _response = self._raw_client.delete_object(object_path, request_options=request_options)
        return _response.data

    def get_object_metadata(
        self, object_path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Returns metadata for a specified object path. Use this to fetch metadata such as object size (size_bytes), its expiry time (expiry_time), or when it arrived on the node holding it (last_updated_at).

        Parameters
        ----------
        object_path : str
            The path of the object to query.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from anduril import Lattice

        client = Lattice(
            client_id="YOUR_CLIENT_ID",
            client_secret="YOUR_CLIENT_SECRET",
        )
        client.objects.get_object_metadata(
            object_path="objectPath",
        )
        """
        _response = self._raw_client.get_object_metadata(object_path, request_options=request_options)
        return _response.headers


class AsyncObjectsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawObjectsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawObjectsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawObjectsClient
        """
        return self._raw_client

    async def list_objects(
        self,
        *,
        prefix: typing.Optional[str] = None,
        since_timestamp: typing.Optional[dt.datetime] = None,
        page_token: typing.Optional[str] = None,
        all_objects_in_mesh: typing.Optional[bool] = None,
        max_page_size: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncPager[PathMetadata, ListResponse]:
        """
        Lists objects in your environment. You can define a prefix to list a subset of your objects. If you do not set a prefix, Lattice returns all available objects. By default this endpoint will list local objects only.

        Parameters
        ----------
        prefix : typing.Optional[str]
            Filters the objects based on the specified prefix path. If no path is specified, all objects are returned.

        since_timestamp : typing.Optional[dt.datetime]
            Filters out objects whose `last_updated_at` is earlier than this timestamp.

            `last_updated_at` records when an object arrived on the node that holds it, so this filter selects objects that arrived since the given time. It is not the time the object was authored: a copy that reaches a node later carries the later arrival time.

        page_token : typing.Optional[str]
            Opaque cursor for continuing the same list request. Start a new listing without the previous cursor if any query parameter or listing scope changes.

        all_objects_in_mesh : typing.Optional[bool]
            Lists objects across all environment nodes in a Lattice Mesh. When false or unset, only objects held by the local node are returned.

        max_page_size : typing.Optional[int]
            Sets the maximum number of items that should be returned on a single page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncPager[PathMetadata, ListResponse]
            Successful operation

        Examples
        --------
        import asyncio

        from anduril import AsyncLattice

        client = AsyncLattice(
            client_id="YOUR_CLIENT_ID",
            client_secret="YOUR_CLIENT_SECRET",
        )


        async def main() -> None:
            response = await client.objects.list_objects()
            async for item in response:
                print(item)
            # alternatively, you can paginate page-by-page
            async for page in response.iter_pages():
                print(page)


        asyncio.run(main())
        """
        return await self._raw_client.list_objects(
            prefix=prefix,
            since_timestamp=since_timestamp,
            page_token=page_token,
            all_objects_in_mesh=all_objects_in_mesh,
            max_page_size=max_page_size,
            request_options=request_options,
        )

    async def get_object(
        self,
        object_path: str,
        *,
        accept_encoding: typing.Optional[GetObjectRequestAcceptEncoding] = None,
        priority: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Fetches an object from your environment using the objectPath path parameter.

        The node serves objects it already stores regardless of their size. Otherwise, it pulls a full copy from another node and stores it locally before sending any object data.

        Before pulling, the node checks the object size for that path, which it also reports in the `Content-Length` header of a `HEAD` response. If that size exceeds the node's object size limit (the same limit as for uploads), the node returns HTTP 507 (`INSUFFICIENT_STORAGE`) without pulling the object. If the node doesn't know the size for that path (for example, after a recent upload to another node), it tries to pull the object without checking its size.

        Parameters
        ----------
        object_path : str
            The path of the object to fetch.

        accept_encoding : typing.Optional[GetObjectRequestAcceptEncoding]
            If set, Lattice will compress the response using the specified compression method. If the header is not defined, or the compression method is set to `identity`, no compression will be applied to the response.

        priority : typing.Optional[str]
            Indicates a client's preference for the priority of the response. The value is a structured header as defined in RFC 9218. If you do not set the header, Lattice uses the default priority set for the environment. Incremental delivery directives are not supported and will be ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]
            Successful operation

        Examples
        --------
        import asyncio

        from anduril import AsyncLattice

        client = AsyncLattice(
            client_id="YOUR_CLIENT_ID",
            client_secret="YOUR_CLIENT_SECRET",
        )


        async def main() -> None:
            await client.objects.get_object(
                object_path="objectPath",
            )


        asyncio.run(main())
        """
        async with self._raw_client.get_object(
            object_path, accept_encoding=accept_encoding, priority=priority, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def upload_object(
        self,
        object_path: str,
        *,
        request: typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PathMetadata:
        """
        Uploads an object. A node's default object size limit is 1 GiB (1,073,741,824 bytes). A node can have a higher configured limit, up to 100 GiB (107,374,182,400 bytes). The limit can't be set below 1 GiB.

        If the value of the required `Content-Length` header exceeds the node's limit, the node returns HTTP 413 (`CONTENT_TOO_LARGE`). The error message gives the limit in bytes.

        Parameters
        ----------
        object_path : str
            Path of the Object that is to be uploaded.

        request : typing.Union[bytes, typing.Iterator[bytes], typing.AsyncIterator[bytes]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PathMetadata
            Successful upload

        Examples
        --------
        import asyncio

        from anduril import AsyncLattice

        client = AsyncLattice(
            client_id="YOUR_CLIENT_ID",
            client_secret="YOUR_CLIENT_SECRET",
        )


        async def main() -> None:
            await client.objects.upload_object(
                object_path="objectPath",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_object(object_path, request=request, request_options=request_options)
        return _response.data

    async def delete_object(self, object_path: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes an object from your environment given the objectPath path parameter.

        Parameters
        ----------
        object_path : str
            The path of the object to delete.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from anduril import AsyncLattice

        client = AsyncLattice(
            client_id="YOUR_CLIENT_ID",
            client_secret="YOUR_CLIENT_SECRET",
        )


        async def main() -> None:
            await client.objects.delete_object(
                object_path="objectPath",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_object(object_path, request_options=request_options)
        return _response.data

    async def get_object_metadata(
        self, object_path: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, str]:
        """
        Returns metadata for a specified object path. Use this to fetch metadata such as object size (size_bytes), its expiry time (expiry_time), or when it arrived on the node holding it (last_updated_at).

        Parameters
        ----------
        object_path : str
            The path of the object to query.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from anduril import AsyncLattice

        client = AsyncLattice(
            client_id="YOUR_CLIENT_ID",
            client_secret="YOUR_CLIENT_SECRET",
        )


        async def main() -> None:
            await client.objects.get_object_metadata(
                object_path="objectPath",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_object_metadata(object_path, request_options=request_options)
        return _response.headers
